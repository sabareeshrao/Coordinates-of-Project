# Chinook data provenance

Source: [lerocha/chinook-database](https://github.com/lerocha/chinook-database), official [v1.4.5 release](https://github.com/lerocha/chinook-database/releases/tag/v1.4.5) and corresponding [pinned SQLite file](https://github.com/lerocha/chinook-database/blob/4a944a942426e1f3263fe539155fb7ef92b04b4a/ChinookDatabase/DataSources/Chinook_Sqlite.sqlite). The database is official, not a reconstructed or substituted sample.

- Tag v1.4.5 → commit 4a944a942426e1f3263fe539155fb7ef92b04b4a.
- Repository binary Git blob b559c7394abe5dedc1944483de9d715a7fcaa2e8; 1,067,008 bytes.
- SHA-256 bdf635be69850bd3be09c9a2dbeef7ddfb80036bd3ef3381383cd03b61e4a61a.
- MIT [license](CHINOOK-LICENSE.md), exact notice from the pinned upstream revision.
- Download source and checksums: source.json. The source file is a pinned repository blob, not the moving master branch.
- Retrieved exact bytes through GitHub, verified Git blob identity and SHA-256, then independently ran download.py against the pinned raw URL and verified its SHA-256, integrity and read-only probe. The database binary is ignored in Git and is not embedded in the educational IDE.

Run from project/:

```sh
uv run --locked python download.py
uv run --locked python download.py --verify-only --report results/snapshot.json
# Or use a previously downloaded exact byte-for-byte copy:
uv run --locked python download.py --from-file /path/to/Chinook_Sqlite.sqlite
```

The helper rejects invalid existing databases and does not overwrite them. Move an invalid copy out of the way before setup. Install bytes into data/chinook.db and verify the checksum before use. Database metadata and read-only proof from this batch are in verified_snapshot.json.

## Observed database facts

| Table | Rows |
|---|---:|
| Album | 347 |
| Artist | 275 |
| Customer | 59 |
| Employee | 8 |
| Genre | 25 |
| Invoice | 412 |
| InvoiceLine | 2240 |
| MediaType | 5 |
| Playlist | 18 |
| PlaylistTrack | 8715 |
| Track | 3503 |

The first invoice timestamp is 2009-01-01 00:00:00; the last is 2013-12-22 00:00:00. The SQLite quick check and foreign-key check returned no failures. The current data year is 2013, not the machine's current calendar year. The sample contains synthetic customer/employee contact fields; do not use them in benchmark answers or include them indiscriminately in later model context. For actual private datasets, the future agent needs a restrictive analytics column policy.
