# nanochat — upstream history audit

Pinned revision: [`92d63d4e8bb4df75c3b71618f31ddde2378b2bcd`](https://github.com/karpathy/nanochat/tree/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd). Examined all **441** reachable commit metadata records returned by the GitHub commits API (five nonempty pages and one empty terminal page), from 2025-10-13T13:49:24Z to 2026-07-03T22:54:57Z. Reviewed the initial tree and 11 selected change sets for affected paths; not a line-by-line review of every historical diff. Commit author dates can be nonmonotonic and merge commits do not reveal exact authoring order.

| Commit | Author date (UTC) | Historical evidence / learning implication |
|---|---|---|
| [3a5e0bc50b12](https://github.com/karpathy/nanochat/commit/3a5e0bc50b123f37220f1ace6813f080455d19f3) | 2025-10-13 | Initial snapshot already includes tokenizer, model, data loading, base training, SFT/RL, checkpointing, evaluation and inference; internal authoring chronology is not recoverable from this commit. |
| [2ff7d512528a](https://github.com/karpathy/nanochat/commit/2ff7d512528a6f50886e47f1e86c995d352ab2c9) | 2026-01-11 | Introduces Flash Attention 3; keep attention abstraction before attention consumers. |
| [43c29dd9d56b](https://github.com/karpathy/nanochat/commit/43c29dd9d56b43b9ce8165fb112b676159f63a52) | 2026-01-13 | Refactors loader around BOS alignment and epoch tracking; teach data packing before base training. |
| [41bb2eac320b](https://github.com/karpathy/nanochat/commit/41bb2eac320b927ec093d31db63d8b8a4aac6b2c) | 2026-01-29 | Combines AdamW and Muon; use current unified optimizer and omit removed standalone modules. |
| [1ddaad1c1c37](https://github.com/karpathy/nanochat/commit/1ddaad1c1c37f3553a59f556bc757c4aea585bef) | 2026-01-31 | Removes midtraining script; teach base training directly before SFT. |
| [6079f78fc383](https://github.com/karpathy/nanochat/commit/6079f78fc383a874cc031c92630c924397384c6e) | 2026-02-03 | Introduces FP8 training integration; teach FP8 support before optional FP8 use in base training. |
| [83dccc20aeab](https://github.com/karpathy/nanochat/commit/83dccc20aeab357ae4bb30d9c2ce938763efa929) | 2026-03-03 | Restores completion-only SFT masking; teach conversation rendering and masks before SFT packing and loss. |
| [324e69c45d36](https://github.com/karpathy/nanochat/commit/324e69c45d3606095adb6b409078647145165454) | 2026-03-04 | Switches training dataset to ClimbMix; teach current dataset acquisition and tokenizer/data loader instead of obsolete FineWeb-only flow. |
| [ca366eb18dd2](https://github.com/karpathy/nanochat/commit/ca366eb18dd23cb2e15072a1b5f3d76f2b7ac028) | 2026-07-03 | Allocates inference cache using COMPUTE_DTYPE; teach compute dtype and KV cache helpers before cache use. |
| [2ce972a3696b](https://github.com/karpathy/nanochat/commit/2ce972a3696b92b0ed1c74ed2af7b6c465b50b0d) | 2026-07-03 | Uses exact raw token bytes for bits-per-byte evaluation; teach byte decoding, token_bytes.pt generation and load before evaluation. |
| [a9d0a862c608](https://github.com/karpathy/nanochat/commit/a9d0a862c6085fad013d370e71c14b1e9431a14c) | 2026-07-03 | Unifies optimizer implementations further; teach the current fused kernels, shared optimizer and GPT optimizer setup. |
| [eb16d017f28f](https://github.com/karpathy/nanochat/commit/eb16d017f28f9642958e09ca9b2c42667159031f) | 2026-07-03 | Adds inference benchmarking; teach model/cache/engine and checkpointed execution before benchmarking. |
| [92d63d4e8bb4](https://github.com/karpathy/nanochat/commit/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd) | 2026-07-03 | Pinned snapshot; retain exact final source, not historical file revisions. |

The replay is a dependency-informed reconstruction of the pinned snapshot, **not actual Git history**. Historical source is not inserted into the current map. Full commit metadata is in `upstream-history.json`.
