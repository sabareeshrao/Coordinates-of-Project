"""Local API: load a persisted index once; fail closed until configured."""
from contextlib import asynccontextmanager
from threading import Lock
from fastapi import FastAPI, HTTPException
from config import Config
from store import Store
from retrieve import Retriever
from answer import Generator, QA
from schemas import Ask, Answer


def create_app(engine=None):
    @asynccontextmanager
    async def lifespan(app):
        if engine is not None:
            app.state.engine=engine
            app.state.store=None
        else:
            cfg=Config.load()
            if cfg.threshold is None:
                raise RuntimeError("Calibrate and configure RERANK_THRESHOLD first")
            store=Store(cfg)
            index,nodes,_=store.open(cfg.size)
            app.state.store=store
            app.state.engine=QA(Retriever(index,nodes,cfg.rerank),Generator(cfg.answer_model),cfg.threshold)
        app.state.lock=Lock()
        yield

    app=FastAPI(title="Document Q&A",lifespan=lifespan)

    @app.get("/health")
    def health():
        try:
            if app.state.store is not None:
                app.state.store.client.get_collections()
            return {"status":"ok"}
        except Exception:
            raise HTTPException(503,"Index unavailable")

    @app.post("/ask",response_model=Answer)
    def ask(body: Ask):
        if not body.question.strip():
            raise HTTPException(422,"Question must not be blank")
        try:
            with app.state.lock:
                result,_=app.state.engine.ask(body.question.strip())
            return result
        except Exception:
            raise HTTPException(503,"Research service unavailable; check local configuration")

    return app


app=create_app()
