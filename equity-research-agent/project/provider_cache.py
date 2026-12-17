"""Local, bounded, transactional JSON cache. No pickle or request-supplied paths."""
from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timedelta
from pathlib import Path

from provider_contracts import Capture, ProviderFailure, ROOT, VERSIONS, canonical_model, now_utc
from data_contracts import digest_text, stable_id


def cache_key(request, grant=None):
    parts=[VERSIONS[request.provider],request.model_dump(mode="json"),grant.fingerprint if grant else None]
    if request.provider=="yfinance":
        parts.append("historical-market-v3") # additional current valuation hints
    elif request.provider=="tavily":
        parts.append("news-projection-v2") # excerpt grant and date-exclusion semantics
    return stable_id("cache",*parts)


def cache_ttl(policy,request,grant,at):
    ttl=policy.ttl(request)
    if (request.provider=="fixture" and policy.mode!="offline") or (request.provider!="fixture" and (policy.mode!="live" or not policy.live_authorized)):
        return 0
    if request.provider!="fixture":
        if grant is None or not grant.matches(request,at):
            return 0
        ttl=min(ttl,grant.retention_seconds)
    return ttl


class DiskCache:
    """One fixed DB in a trusted local project root; no filenames from requests."""
    def __init__(self,policy,root: Path=ROOT):
        self.policy=policy
        self.directory=Path(root)/"cache"/"provider-v1"
        self.path=self.directory/"captures.sqlite3"

    def _check_paths(self):
        for path in (self.directory.parent,self.directory,self.path,
                     self.path.with_name(self.path.name+"-journal"),self.path.with_name(self.path.name+"-wal"),
                     self.path.with_name(self.path.name+"-shm")):
            if path.is_symlink() or (path not in (self.directory.parent,self.directory) and path.exists() and not path.is_file()):
                raise OSError("Unsafe cache path")

    @contextmanager
    def _connect(self, timeout=.2):
        self._check_paths()
        self.directory.parent.mkdir(mode=0o700,exist_ok=True)
        self.directory.mkdir(mode=0o700,exist_ok=True)
        self._check_paths()
        # POSIX mode is defense in depth; root is a trusted local single-user directory.
        if os.name=="posix":
            os.chmod(self.directory.parent,0o700)
            os.chmod(self.directory,0o700)
        fd=os.open(self.path,os.O_CREAT|os.O_RDWR|getattr(os,"O_NOFOLLOW",0),0o600)
        os.close(fd)
        if os.name=="posix":
            os.chmod(self.path,0o600)
        con=sqlite3.connect(self.path,timeout=max(.01,min(timeout,.2)))
        try:
            con.execute("PRAGMA secure_delete=ON")
            con.execute("PRAGMA journal_mode=DELETE")
            # Bound physical DB pages as well as logical payload bytes. SQLite
            # metadata and a transient rollback journal may add bounded overhead.
            pages=max(16,(self.policy.cache_max_bytes+4095)//4096+32)
            con.execute(f"PRAGMA max_page_count={pages}")
            con.execute("""CREATE TABLE IF NOT EXISTS captures(
                key TEXT PRIMARY KEY, body TEXT NOT NULL, digest TEXT NOT NULL,
                expires TEXT NOT NULL, stored TEXT NOT NULL, size INTEGER NOT NULL
                )""")
            con.commit()
            yield con
        finally:
            con.close()

    def get(self,request,grant,at=None,timeout=.2):
        at=at or now_utc()
        ttl=cache_ttl(self.policy,request,grant,at)
        if ttl<=0:
            return None,"disabled"
        key=cache_key(request,grant)
        try:
            with self._connect(timeout) as con:
                con.execute("BEGIN IMMEDIATE")
                con.execute("DELETE FROM captures WHERE expires<=? AND key<>?",(at.isoformat(),key))
                entry=con.execute("SELECT body,digest,expires,stored,size FROM captures WHERE key=?",(key,)).fetchone()
                if not entry:
                    con.commit()
                    return None,"miss"
                body,digest,expires,stored,size=entry
                try:
                    if not isinstance(body,str) or not isinstance(size,int) or size!=len(body.encode("utf-8")) or size>self.policy.max_payload_bytes or digest_text(body)!=digest:
                        raise ValueError("Corrupt entry")
                    capture=Capture.model_validate_json(body)
                    stored_at=datetime.fromisoformat(stored)
                    expires_at=datetime.fromisoformat(expires)
                    if stored_at>at or expires_at<stored_at or capture.retrieved_at>stored_at:
                        raise ValueError("Invalid cache time")
                    # TTL is measured from actual storage, never refreshed by hits;
                    # live retrieval and storage cannot be separated by a new TTL.
                    base=stored_at if request.provider=="fixture" else capture.retrieved_at
                    if at>=min(expires_at,base+timedelta(seconds=ttl)) or (grant and at>=grant.expires_at):
                        disposition="expired"
                    else:
                        capture.check_for(request,at,self.policy.max_payload_bytes,grant)
                        con.commit()
                        return capture,"hit"
                except (ValueError,TypeError,ProviderFailure,OverflowError):
                    disposition="invalid"
                con.execute("DELETE FROM captures WHERE key=?",(key,))
                con.commit()
                return None,disposition
        except (OSError,sqlite3.Error):
            return None,"unavailable"

    def put(self,request,capture,grant,at=None,timeout=.2):
        at=at or now_utc()
        ttl=cache_ttl(self.policy,request,grant,at)
        if ttl<=0:
            return "disabled"
        try:
            capture=Capture.model_validate(capture)
            capture.check_for(request,at,self.policy.max_payload_bytes,grant)
            body=canonical_model(capture)
            size=len(body.encode("utf-8"))
            if size>min(self.policy.max_payload_bytes,self.policy.cache_max_bytes):
                return "oversized"
            base=at if request.provider=="fixture" else capture.retrieved_at
            expires=base+timedelta(seconds=ttl)
            if grant:
                expires=min(expires,grant.expires_at)
            if expires<=at:
                return "expired"
            with self._connect(timeout) as con:
                # Serialized transaction; replace and prune together. No partial file.
                con.execute("BEGIN IMMEDIATE")
                con.execute("DELETE FROM captures WHERE expires<=?",(at.isoformat(),))
                con.execute("INSERT OR REPLACE INTO captures VALUES (?,?,?,?,?,?)",
                    (cache_key(request,grant),body,digest_text(body),expires.isoformat(),at.isoformat(),size))
                count,total=con.execute("SELECT COUNT(*),COALESCE(SUM(size),0) FROM captures").fetchone()
                for key,old_size in con.execute("SELECT key,size FROM captures ORDER BY stored,key").fetchall():
                    if count<=self.policy.cache_max_entries and total<=self.policy.cache_max_bytes:
                        break
                    con.execute("DELETE FROM captures WHERE key=?",(key,))
                    count-=1
                    total-=old_size
                saved=con.execute("SELECT 1 FROM captures WHERE key=?",(cache_key(request,grant),)).fetchone()
                con.commit()
                return "stored" if saved else "evicted"
        except (ProviderFailure,ValueError,TypeError):
            return "invalid"
        except (OSError,sqlite3.Error):
            return "unavailable"

    def purge_expired(self,at=None):
        at=at or now_utc()
        self._check_paths()
        with self._connect() as con:
            con.execute("BEGIN IMMEDIATE")
            count=con.execute("DELETE FROM captures WHERE expires<=?",(at.isoformat(),)).rowcount
            con.commit()
            return count

    def clear(self):
        """Delete only this application's cache records; never recurse/unlink paths."""
        self._check_paths()
        with self._connect() as con:
            con.execute("BEGIN IMMEDIATE")
            count=con.execute("SELECT COUNT(*) FROM captures").fetchone()[0]
            con.execute("DELETE FROM captures")
            con.commit()
            return count
