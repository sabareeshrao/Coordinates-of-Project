# nanochat — Code Coordinate IDE coverage

## Version 3 — history-informed dependency optimization

See [history-audit.md](history-audit.md) and [upstream-history.json](upstream-history.json). All 441 commit metadata records through the pinned revision were inspected, plus the initial tree and 11 selected change sets. This remains a reconstructed learning sequence, not a Git-history view. No historical source was mixed into the pinned snapshot.

| Metric | Previous v2 | Revised v3 |
|---|---:|---:|
| Source coordinates | 762 | 762 |
| Files | 44 | 44 |
| Replay events | 806 | 806 |
| Functional domains | 40 | 40 |
| Mapped static edges | 572 | 625 |
| Structural and procedural constraints | 1661 | 2406 |
| Violations under expanded structural/procedural audit | 3 | 0 |
| Violations under expanded static-reference audit | 3 | 0 |
| File switches between source blocks | 47 | 51 |

The review added 73 static relationship candidates (including corrected script links), removed 20 coarse shell links, and added 745 structural/procedural prerequisite pairs. 43 explicit typed call sites were checked against pinned source lines. Shell commands now target actual execution blocks, not trailing print or cleanup statements, and commented command examples are excluded. Complete invoked modules precede their shell workflows. Artifact producers and consumers are separately ordered; no execution of training is implied. The four extra file switches are accepted to introduce KV-cache helpers before their attention consumers.

### Previously violated procedural prerequisites

- `scripts/base_train.py#L415-L594` before `nanochat/engine.py#L302-L352`: scripts/base_train.py:478 produces base checkpoint; nanochat/engine.py:312 standalone engine demo loads base. Library methods remain available before training.
- `scripts/chat_sft.py#L330-L490` before `scripts/chat_rl.py#L73-L74`: scripts/chat_sft.py:395 produces chatsft_checkpoints; scripts/chat_rl.py:74 loads SFT checkpoint for RL.
- `nanochat/gpt.py#L157-L201` before `nanochat/gpt.py#L203-L268`: nanochat/gpt.py:157-201 creates model state; 203-268 initializes actual tensor weights.

### Previously violated mapped static references

- `nanochat/engine.py#L115-L117` before `nanochat/gpt.py#L84-L128`: nanochat/gpt.py:113: k_cache, v_cache = kv_cache.get_layer_cache(self.layer_idx) → nanochat/engine.py:115-117 (KVCache.get_layer_cache)
- `nanochat/engine.py#L119-L121` before `nanochat/gpt.py#L84-L128`: nanochat/gpt.py:123: kv_cache.advance(T) → nanochat/engine.py:119-121 (KVCache.advance)
- `nanochat/engine.py#L111-L113` before `nanochat/gpt.py#L459-L524`: nanochat/gpt.py:467: T0 = 0 if kv_cache is None else kv_cache.get_pos() → nanochat/engine.py:111-113 (KVCache.get_pos)

### Revised replay phases (contiguous runs)

- 01 · Repository and compute foundations: 37 coordinates
- 02 · Data acquisition and tokenizer: 31 coordinates
- 03 · Tokenizer training and evaluation: 48 coordinates
- 04 · Distributed document packing: 4 coordinates
- 05 · Attention, precision and optimizer kernels: 36 coordinates
- 06 · Transformer model and model cost helpers: 29 coordinates
- 07 · Checkpointing, loss and inference library: 29 coordinates
- 06 · Transformer model and model cost helpers: 2 coordinates
- 07 · Checkpointing, loss and inference library: 2 coordinates
- 06 · Transformer model and model cost helpers: 2 coordinates
- 07 · Checkpointing, loss and inference library: 8 coordinates
- 08 · Task datasets and reusable evaluation: 80 coordinates
- 09 · Base model pretraining: 105 coordinates
- 10 · Standalone base evaluation: 2 coordinates
- 11 · Supervised fine-tuning and chat evaluation: 73 coordinates
- 12 · Reinforcement learning: 43 coordinates
- 13 · Chat inference and performance benchmark: 29 coordinates
- 14 · Verification: 93 coordinates
- 15 · Experiment workflows: 44 coordinates
- 16 · Research and scaling analysis: 65 coordinates

There are 16 distinct named phases and 20 contiguous runs. Revisits occur when prerequisites cross file boundaries. Dynamic dispatch and indirect references are not exhaustively resolved. Browser-level UI acceptance remains unverified.

### Replay migration and reproducibility

- Version 1 → 3: 807 prefixes verified; at most 392 additional events revealed.
- Version 2 → 3: 807 prefixes verified; at most 365 additional events revealed.
- All 806 forward/reverse events, unique IDs, file-creation adjacency and phase coverage checked.
- Run `node generate-data.cjs` in this directory to regenerate the base extraction, validate Git hashes, apply `optimize-replay.cjs`, and preserve both historical prefix arrays. Data/coverage are versioned; upstream training and real-browser tests were not executed.

---

## Version 2 baseline extraction audit (historical)


Pinned source: [karpathy/nanochat @ 92d63d4e8bb4df75c3b71618f31ddde2378b2bcd](https://github.com/karpathy/nanochat/tree/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd). Reconstructed educational sequence, not Git history. MIT-licensed source; license copied separately.

## Inventory and checks

- Tracked files: 53; included files: 44; exclusions: 9.
- Functional domains: 40; coordinates: 762; replay events: 806 (44 file creation + 762 block introductions).
- Nonblank source lines covered: 9687/9687. Source paths and upstream blob identifiers matched; ranges valid and non-overlapping. The release was independently checked by recomputing the Git SHA-1 object hash of every embedded source file; all 44 matched. All forward and reverse event transitions validated by the generator.
- Parser: conservative Python lexical scanner, indentation and string/bracket continuation aware; top-level statements, class headers, direct methods, consecutive import/assignment groups; notebooks use raw JSON cell ranges; shell and TOML use command/section boundaries. Not AST/compiler-complete. Comments are source-derived or short explanatory summaries; nested function bodies remain in enclosing coordinates.
- Mapped static reference edges: 572; initial source-inventory-order violations: 43; residual order exceptions: 0; structural/procedural constraints: 1661, violations: 0. File switches: 47. Import/call resolution is conservative, not a runtime call graph. Dynamic dispatch, indirect calls, external symbols, grouped secondary definitions and aliasing may remain unresolved. 0 recorded internal unresolved references.
- Browser acceptance: not executed by the generator; requires actual browser verification. No upstream training execution was performed.
- Block kinds: import: 40, declaration: 141, field: 136, method: 268, type: 33, initializer: 79, config: 65.

## Domains

| Domain | Coordinates | Primary files | Member files | Responsibility |
|---|---:|---:|---:|---|
| Project setup | 10 | 3 | 3 | Sets up the Python environment, project dependencies and repository rules. |
| Compute setup | 10 | 1 | 1 | Chooses devices and numeric precision and initializes the compute environment. |
| Distributed computing | 4 | 0 | 1 | Coordinates multiple processes and distributed execution. |
| Logging & metrics | 11 | 0 | 1 | Reports progress, logs messages and tracks hardware capabilities. |
| Dataset acquisition | 10 | 1 | 3 | Finds, downloads and reads training documents. |
| Data packing | 5 | 1 | 2 | Batches, tokenizes and packs documents for distributed training. |
| BPE tokenizer | 55 | 3 | 3 | Trains, stores and applies the byte-pair tokenizer. |
| Conversation formatting | 7 | 0 | 2 | Turns chat messages into token sequences and loss masks. |
| Tokenizer evaluation | 23 | 1 | 2 | Measures tokenizer behavior and compression. |
| Model configuration | 3 | 0 | 2 | Defines the model's size and structural settings. |
| Attention & embeddings | 7 | 0 | 1 | Builds attention, rotary positions and attention windows. |
| Feed-forward layers | 3 | 0 | 1 | Applies the feed-forward transformation within each transformer block. |
| Transformer model | 12 | 1 | 1 | Assembles, initializes and executes the GPT model. |
| Flash Attention | 36 | 2 | 2 | Chooses optimized or fallback attention implementations. |
| FP8 computation | 14 | 1 | 2 | Converts and multiplies tensors using reduced precision. |
| AdamW optimization | 7 | 0 | 2 | Updates parameters with AdamW. |
| Muon optimization | 2 | 0 | 2 | Updates matrix parameters with the Muon optimizer. |
| Distributed optimizer | 15 | 2 | 3 | Coordinates optimizer updates and communication across devices. |
| Training schedules | 6 | 0 | 3 | Controls learning rates, momentum and weight decay. |
| Base training | 99 | 1 | 1 | Trains the base language model and manages its training loop. |
| Checkpoints | 14 | 1 | 1 | Saves, restores and locates model and optimizer state. |
| Supervised fine-tuning | 65 | 1 | 1 | Trains the model on formatted conversations and instruction tasks. |
| Reinforcement learning | 42 | 1 | 1 | Samples responses, scores them and updates the model using rewards. |
| KV cache | 9 | 0 | 2 | Stores and reuses attention keys and values during generation. |
| Token sampling | 3 | 0 | 2 | Chooses the next token from model scores. |
| Generation engine | 26 | 2 | 3 | Runs autoregressive generation and manages per-sequence state. |
| Calculator tools | 3 | 0 | 1 | Evaluates calculator expressions during generation. |
| Command-line chat | 22 | 1 | 1 | Runs interactive conversations in a terminal. |
| Code execution | 16 | 2 | 2 | Runs generated code for benchmark verification. |
| Loss evaluation | 2 | 1 | 1 | Measures language-model loss and bits per byte. |
| Task datasets | 41 | 5 | 6 | Loads benchmark and conversation tasks and defines their examples. |
| Task contracts | 35 | 2 | 2 | Defines common task interfaces and combines task datasets. |
| Benchmark prompts | 8 | 0 | 1 | Formats evaluation prompts and batches candidate token sequences. |
| Benchmark evaluation | 9 | 2 | 2 | Scores model predictions across evaluation examples and tasks. |
| Chat evaluation | 5 | 1 | 1 | Evaluates chat answers using generative and categorical tasks. |
| Inference performance | 13 | 1 | 2 | Measures model costs, throughput and inference performance. |
| Training workflows | 44 | 4 | 4 | Runs coordinated shell commands for training, evaluation and experiments. |
| Scaling experiments | 13 | 1 | 2 | Analyzes how performance and compute change with model scale. |
| Reference data preparation | 14 | 1 | 1 | Prepares reference datasets for development and comparison. |
| Compute estimation | 39 | 1 | 1 | Estimates compute requirements for model evaluations. |

## Exclusions

- `.claude/skills/read-arxiv-paper/SKILL.md`: Documentation or development notes, not executable implementation
- `LICENSE`: Preserved separately as upstream license
- `README.md`: Documentation or development notes, not executable implementation
- `dev/LEADERBOARD.md`: Documentation or development notes, not executable implementation
- `dev/LOG.md`: Documentation or development notes, not executable implementation
- `dev/nanochat.png`: Binary development image
- `dev/scaling_laws_jan26.png`: Binary development image
- `nanochat/__init__.py`: Empty package marker; no source block
- `uv.lock`: Generated dependency lock; package requirements in pyproject.toml

## Mixed-domain files

### nanochat/common.py — primary: Compute setup
- L1–11: import — Compute setup
- L13–16: _DTYPE_MAP — Compute setup
- L17–31: _detect_compute_dtype — Compute setup
- L32–32: COMPUTE_DTYPE — Compute setup
- L34–35: ColoredFormatter — Compute setup
- L36–43: ColoredFormatter.COLORS — Compute setup
- L44–45: ColoredFormatter.RESET — Compute setup
- L46–58: ColoredFormatter.format — Compute setup
- L60–66: setup_default_logging — Logging & metrics
- L68–68: setup_default_logging — Logging & metrics
- L69–69: logger — Logging & metrics
- L71–80: get_base_dir — Dataset acquisition
- L82–116: download_file_with_lock — Dataset acquisition
- L118–121: print0 — Logging & metrics
- L123–135: print_banner — Logging & metrics
- L137–142: is_ddp_requested — Distributed computing
- L144–149: is_ddp_initialized — Distributed computing
- L151–161: get_dist_info — Distributed computing
- L163–172: autodetect_device_type — Compute setup
- L174–209: compute_init — Compute setup
- L211–214: compute_cleanup — Distributed computing
- L216–217: DummyWandb — Logging & metrics
- L218–219: DummyWandb.__init__ — Logging & metrics
- L220–221: DummyWandb.log — Logging & metrics
- L222–223: DummyWandb.finish — Logging & metrics
- L225–279: get_peak_flops — Logging & metrics
- L281–328: get_peak_bandwidth — Logging & metrics

### nanochat/core_eval.py — primary: Benchmark evaluation
- L1–12: import — Benchmark evaluation
- L14–33: render_prompts_mc — Benchmark prompts
- L36–53: render_prompts_schema — Benchmark prompts
- L56–83: render_prompts_lm — Benchmark prompts
- L86–101: find_common_length — Benchmark prompts
- L104–110: stack_sequences — Benchmark prompts
- L113–120: batch_sequences_mc — Benchmark prompts
- L123–130: batch_sequences_schema — Benchmark prompts
- L133–141: batch_sequences_lm — Benchmark prompts
- L144–164: forward_model — Benchmark evaluation
- L167–241: evaluate_example — Benchmark evaluation
- L244–262: evaluate_task — Benchmark evaluation

### nanochat/engine.py — primary: Generation engine
- L1–21: import — Generation engine
- L23–33: timeout — Calculator tools
- L35–44: eval_with_timeout — Calculator tools
- L46–79: use_calculator — Calculator tools
- L81–90: KVCache — KV cache
- L92–104: KVCache.__init__ — KV cache
- L106–109: KVCache.reset — KV cache
- L111–113: KVCache.get_pos — KV cache
- L115–117: KVCache.get_layer_cache — KV cache
- L119–121: KVCache.advance — KV cache
- L123–137: KVCache.prefill — KV cache
- L139–156: sample_next_token — Token sampling
- L158–160: RowState — Generation engine
- L161–167: RowState.__init__ — Generation engine
- L169–169: Engine — Generation engine
- L171–173: Engine.__init__ — Generation engine
- L175–275: Engine.generate — Generation engine
- L277–299: Engine.generate_batch — Generation engine
- L302–352: if — Generation engine

### nanochat/gpt.py — primary: Transformer model
- L1–26: from — Transformer model
- L28–29: GPTConfig — Model configuration
- L30–39: GPTConfig.sequence_len — Model configuration
- L42–43: norm — Transformer model
- L45–48: Linear — Transformer model
- L49–50: Linear.forward — Transformer model
- L53–55: has_ve — Attention & embeddings
- L57–65: apply_rotary_emb — Attention & embeddings
- L67–67: CausalSelfAttention — Attention & embeddings
- L68–82: CausalSelfAttention.__init__ — Attention & embeddings
- L84–128: CausalSelfAttention.forward — Attention & embeddings
- L131–131: MLP — Feed-forward layers
- L132–135: MLP.__init__ — Feed-forward layers
- L137–141: MLP.forward — Feed-forward layers
- L144–144: Block — Transformer model
- L145–148: Block.__init__ — Transformer model
- L150–153: Block.forward — Transformer model
- L156–156: GPT — Transformer model
- L157–201: GPT.__init__ — Transformer model
- L203–268: GPT.init_weights — Transformer model
- L270–285: GPT._precompute_rotary_embeddings — Attention & embeddings
- L287–314: GPT._compute_window_sizes — Attention & embeddings
- L316–317: GPT.get_device — Transformer model
- L319–339: GPT.estimate_flops — Inference performance
- L341–349: GPT.num_matmul_params — Inference performance
- L351–360: GPT.estimate_decode_flops — Inference performance
- L362–372: GPT.estimate_prefill_flops — Inference performance
- L374–378: GPT.kv_bytes_per_token — Inference performance
- L380–388: GPT.kv_read_bytes — Inference performance
- L390–417: GPT.num_scaling_params — Inference performance
- L419–457: GPT.setup_optimizer — Distributed optimizer
- L459–524: GPT.forward — Transformer model
- L526–555: GPT.generate — Generation engine

### nanochat/optim.py — primary: Distributed optimizer
- L1–21: import — Distributed optimizer
- L23–98: adamw_step_fused — AdamW optimization
- L100–108: polar_express_coeffs — Distributed optimizer
- L111–180: muon_step_fused — Muon optimization
- L182–259: MuonAdamW — AdamW optimization
- L260–272: MuonAdamW.__init__ — Distributed optimizer
- L274–293: MuonAdamW._reduce_adamw — AdamW optimization
- L295–318: MuonAdamW._reduce_muon — Distributed optimizer
- L320–360: MuonAdamW._compute_adamw — AdamW optimization
- L362–417: MuonAdamW._compute_muon — Distributed optimizer
- L419–426: MuonAdamW._finish_gathers — Distributed optimizer
- L428–459: MuonAdamW.step — Distributed optimizer

### nanochat/tokenizer.py — primary: BPE tokenizer
- L1–7: import — BPE tokenizer
- L9–21: SPECIAL_TOKENS — BPE tokenizer
- L23–26: SPLIT_PATTERN — BPE tokenizer
- L28–32: import — BPE tokenizer
- L34–35: RustBPETokenizer — BPE tokenizer
- L37–39: RustBPETokenizer.__init__ — BPE tokenizer
- L41–61: RustBPETokenizer.train_from_iterator — BPE tokenizer
- L63–68: RustBPETokenizer.from_directory — BPE tokenizer
- L70–78: RustBPETokenizer.from_pretrained — BPE tokenizer
- L80–81: RustBPETokenizer.get_vocab_size — BPE tokenizer
- L83–84: RustBPETokenizer.get_special_tokens — BPE tokenizer
- L86–87: RustBPETokenizer.id_to_token — BPE tokenizer
- L89–91: RustBPETokenizer.encode_special — BPE tokenizer
- L93–94: RustBPETokenizer.get_bos_token_id — BPE tokenizer
- L96–121: RustBPETokenizer.encode — BPE tokenizer
- L123–124: RustBPETokenizer.__call__ — BPE tokenizer
- L126–127: RustBPETokenizer.decode — BPE tokenizer
- L129–130: RustBPETokenizer.decode_single_token_bytes — BPE tokenizer
- L132–138: RustBPETokenizer.save — BPE tokenizer
- L140–224: RustBPETokenizer.render_conversation — Conversation formatting
- L226–239: RustBPETokenizer.visualize_tokenization — Tokenizer evaluation
- L241–259: RustBPETokenizer.render_for_completion — Conversation formatting
- L261–268: get_tokenizer — BPE tokenizer
- L270–279: get_token_bytes — BPE tokenizer

### scripts/base_eval.py — primary: Benchmark evaluation
- L1–37: import — Benchmark evaluation
- L39–42: EVAL_BUNDLE_URL — Benchmark evaluation
- L45–54: place_eval_bundle — Dataset acquisition
- L57–123: evaluate_core — Benchmark evaluation
- L125–239: main — Benchmark evaluation
- L242–243: if — Benchmark evaluation

### scripts/base_train.py — primary: Base training
- L1–14: import — Base training
- L15–15: os — Base training
- L16–36: import — Base training
- L37–37: print_banner — Base training
- L39–41: parser — Base training
- L42–43: parser — Base training
- L44–45: parser — Base training
- L46–47: parser — Base training
- L48–48: parser — Base training
- L49–50: parser — Base training
- L51–51: parser — Base training
- L52–52: parser — Base training
- L53–53: parser — Base training
- L54–54: parser — Base training
- L55–56: parser — Base training
- L57–57: parser — Base training
- L58–58: parser — Base training
- L59–60: parser — Base training
- L61–61: parser — Base training
- L62–62: parser — Base training
- L63–63: parser — Base training
- L64–64: parser — Base training
- L65–65: parser — Base training
- L66–66: parser — Base training
- L67–67: parser — Base training
- L68–68: parser — Base training
- L69–69: parser — Base training
- L70–70: parser — Base training
- L71–72: parser — Base training
- L73–73: parser — Base training
- L74–74: parser — Base training
- L75–75: parser — Base training
- L76–76: parser — Base training
- L77–77: parser — Base training
- L78–79: parser — Base training
- L80–85: args — Base training
- L86–89: ddp — Base training
- L90–95: if — Base training
- L96–96: print0 — Base training
- L98–99: use_dummy_wandb — Base training
- L100–100: wandb_run — Base training
- L102–103: from — Base training
- L104–104: using_fa3 — Base training
- L105–117: if — Base training
- L119–121: tokenizer — Base training
- L122–123: token_bytes — Base training
- L124–124: print0 — Base training
- L126–143: build_model_meta — Model configuration
- L145–146: model — Base training
- L147–148: model_config — Base training
- L149–149: print0 — Base training
- L150–150: model — Base training
- L151–151: model — Base training
- L153–154: base_dir — Base training
- L155–157: output_dirname — Base training
- L158–162: if — Base training
- L164–192: if — Base training
- L194–240: disable_fp8 — FP8 computation
- L242–245: orig_model — Base training
- L246–246: model — Base training
- L248–252: param_counts — Base training
- L253–253: print0 — Base training
- L254–255: for — Base training
- L256–257: num_params — Base training
- L258–258: print0 — Base training
- L260–267: get_scaling_params — Scaling experiments
- L268–269: num_scaling_params — Base training
- L271–272: d12_ref — Base training
- L273–274: D_REF — Base training
- L276–279: total_batch_size — Base training
- L280–284: if — Base training
- L286–287: batch_lr_scale — Base training
- L288–288: batch_ratio — Base training
- L289–294: if — Base training
- L296–302: weight_decay_scaled — Base training
- L303–304: if — Base training
- L306–316: optimizer — Base training
- L318–320: if — Base training
- L322–324: scaler — Base training
- L325–326: if — Base training
- L328–330: dataloader_resume_state_dict — Base training
- L331–333: train_loader — Base training
- L335–339: assert — Base training
- L340–353: if — Base training
- L354–354: total_tokens — Base training
- L355–355: print0 — Base training
- L356–356: print0 — Base training
- L357–357: print0 — Base training
- L359–369: get_lr_multiplier — Training schedules
- L371–382: get_muon_momentum — Training schedules
- L384–386: get_weight_decay — Training schedules
- L388–404: if — Base training
- L406–407: tokens_per_fwdbwd — Base training
- L408–408: world_tokens_per_fwdbwd — Base training
- L409–409: assert — Base training
- L410–410: grad_accum_steps — Base training
- L411–411: print0 — Base training
- L412–412: print0 — Base training
- L413–413: print0 — Base training
- L415–594: while — Base training
- L596–597: print0 — Base training
- L598–598: print0 — Base training
- L599–600: if — Base training
- L602–603: wandb_run — Base training
- L604–604: compute_cleanup — Base training

### scripts/chat_rl.py — primary: Reinforcement learning
- L1–28: import — Reinforcement learning
- L30–32: parser — Reinforcement learning
- L33–34: parser — Reinforcement learning
- L35–36: parser — Reinforcement learning
- L37–38: parser — Reinforcement learning
- L39–39: parser — Reinforcement learning
- L40–41: parser — Reinforcement learning
- L42–43: parser — Reinforcement learning
- L44–44: parser — Reinforcement learning
- L45–45: parser — Reinforcement learning
- L46–47: parser — Reinforcement learning
- L48–48: parser — Reinforcement learning
- L49–49: parser — Reinforcement learning
- L50–51: parser — Reinforcement learning
- L52–52: parser — Reinforcement learning
- L53–53: parser — Reinforcement learning
- L54–54: parser — Reinforcement learning
- L55–55: parser — Reinforcement learning
- L56–57: parser — Reinforcement learning
- L58–58: parser — Reinforcement learning
- L59–59: parser — Reinforcement learning
- L60–65: args — Reinforcement learning
- L66–67: ddp — Reinforcement learning
- L69–70: use_dummy_wandb — Reinforcement learning
- L71–71: wandb_run — Reinforcement learning
- L73–74: model — Reinforcement learning
- L75–75: engine — Reinforcement learning
- L77–80: train_task — Reinforcement learning
- L81–82: val_task — Reinforcement learning
- L83–83: print0 — Reinforcement learning
- L85–146: get_batch — Reinforcement learning
- L148–191: run_gsm8k_eval — Reinforcement learning
- L193–202: optimizer — Reinforcement learning
- L204–207: for — Reinforcement learning
- L209–212: get_lr_multiplier — Training schedules
- L214–215: print0 — Reinforcement learning
- L216–216: assert — Reinforcement learning
- L217–217: examples_per_rank — Reinforcement learning
- L218–218: print0 — Reinforcement learning
- L220–221: batch_iterator — Reinforcement learning
- L222–323: for — Reinforcement learning
- L325–325: wandb_run — Reinforcement learning
- L326–326: compute_cleanup — Reinforcement learning

### scripts/chat_sft.py — primary: Supervised fine-tuning
- L1–14: import — Supervised fine-tuning
- L15–15: os — Supervised fine-tuning
- L16–31: import — Supervised fine-tuning
- L33–35: parser — Supervised fine-tuning
- L36–37: parser — Supervised fine-tuning
- L38–39: parser — Supervised fine-tuning
- L40–41: parser — Supervised fine-tuning
- L42–42: parser — Supervised fine-tuning
- L43–43: parser — Supervised fine-tuning
- L44–45: parser — Supervised fine-tuning
- L46–47: parser — Supervised fine-tuning
- L48–48: parser — Supervised fine-tuning
- L49–49: parser — Supervised fine-tuning
- L50–51: parser — Supervised fine-tuning
- L52–52: parser — Supervised fine-tuning
- L53–53: parser — Supervised fine-tuning
- L54–54: parser — Supervised fine-tuning
- L55–55: parser — Supervised fine-tuning
- L56–56: parser — Supervised fine-tuning
- L57–57: parser — Supervised fine-tuning
- L58–59: parser — Supervised fine-tuning
- L60–60: parser — Supervised fine-tuning
- L61–61: parser — Supervised fine-tuning
- L62–62: parser — Supervised fine-tuning
- L63–63: parser — Supervised fine-tuning
- L64–65: parser — Supervised fine-tuning
- L66–66: parser — Supervised fine-tuning
- L67–72: args — Supervised fine-tuning
- L73–74: ddp — Supervised fine-tuning
- L75–75: print0 — Supervised fine-tuning
- L76–77: synchronize — Supervised fine-tuning
- L78–83: if — Supervised fine-tuning
- L85–86: use_dummy_wandb — Supervised fine-tuning
- L87–87: wandb_run — Supervised fine-tuning
- L89–91: if — Supervised fine-tuning
- L93–94: model — Supervised fine-tuning
- L96–97: pretrain_user_config — Supervised fine-tuning
- L98–115: for — Supervised fine-tuning
- L117–122: orig_model — Supervised fine-tuning
- L123–123: assert — Supervised fine-tuning
- L124–124: grad_accum_steps — Supervised fine-tuning
- L125–125: print0 — Supervised fine-tuning
- L126–126: print0 — Supervised fine-tuning
- L127–127: print0 — Supervised fine-tuning
- L128–128: token_bytes — Supervised fine-tuning
- L130–132: optimizer — Supervised fine-tuning
- L134–138: base_dir — Supervised fine-tuning
- L139–149: if — Supervised fine-tuning
- L151–152: scaler — Supervised fine-tuning
- L153–154: if — Supervised fine-tuning
- L156–159: for — Supervised fine-tuning
- L161–166: train_tasks — Supervised fine-tuning
- L167–167: train_dataset — Supervised fine-tuning
- L168–168: print0 — Supervised fine-tuning
- L169–177: val_dataset — Supervised fine-tuning
- L178–179: approx_progress — Supervised fine-tuning
- L180–298: sft_data_generator_bos_bestfit — Data packing
- L300–302: train_loader — Supervised fine-tuning
- L304–314: get_lr_multiplier — Training schedules
- L316–320: get_muon_momentum — Training schedules
- L322–324: x — Supervised fine-tuning
- L325–329: min_val_bpb — Supervised fine-tuning
- L330–490: while — Supervised fine-tuning
- L492–493: print0 — Supervised fine-tuning
- L494–494: print0 — Supervised fine-tuning
- L495–495: print0 — Supervised fine-tuning
- L497–498: wandb_run — Supervised fine-tuning
- L499–499: compute_cleanup — Supervised fine-tuning

### tests/test_engine.py — primary: Generation engine
- L1–9: import — Generation engine
- L12–17: MockConfig — Generation engine
- L18–22: MockConfig.n_kv_head — Generation engine
- L25–30: MockModel — Generation engine
- L31–34: MockModel.__init__ — Generation engine
- L36–37: MockModel.get_device — Generation engine
- L39–47: MockModel.forward — Generation engine
- L50–54: ByteTokenizer — Generation engine
- L55–65: ByteTokenizer.__init__ — Generation engine
- L67–68: ByteTokenizer.encode_special — Generation engine
- L70–71: ByteTokenizer.get_bos_token_id — Generation engine
- L73–77: ByteTokenizer.encode — Generation engine
- L79–82: ByteTokenizer.decode — Generation engine
- L84–121: test_kv_cache_basic — KV cache
- L124–155: test_kv_cache_prefill — KV cache
- L158–198: test_multi_sample_first_token_diversity — Generation engine
- L201–211: test_seed_reproducibility — Generation engine
- L214–223: test_temperature_zero_determinism — Token sampling
- L226–235: test_max_tokens_respected — Generation engine
- L238–246: test_num_samples_count — Generation engine
- L249–267: test_different_seeds_introduce_variation_when_temperature_nonzero — Token sampling

### tests/test_optim.py — primary: Distributed optimizer
- L1–13: import — Distributed optimizer
- L15–16: cuda_available — Distributed optimizer
- L18–19: if — Distributed optimizer
- L21–21: DEVICE — Distributed optimizer
- L23–24: ADAMW_SMALL_SHAPE — AdamW optimization
- L25–27: ADAMW_LARGE_SHAPE — AdamW optimization
- L30–45: make_params_and_groups — Distributed optimizer
- L48–61: test_adamw_matches_torch_reference — AdamW optimization
- L64–77: test_determinism — Distributed optimizer
- L80–96: test_convergence — Distributed optimizer
- L99–114: test_muon_update_is_orthogonalized — Muon optimization

### tests/test_tasks.py — primary: Task contracts
- L1–10: import — Task contracts
- L13–14: ToyTask — Task contracts
- L16–19: ToyTask.__init__ — Task contracts
- L21–22: ToyTask.num_examples — Task contracts
- L24–25: ToyTask.get_example — Task contracts
- L28–32: test_task_full — Task contracts
- L35–43: test_task_slicing — Task contracts
- L46–57: test_mixture_covers_all_examples_deterministically — Task contracts
- L60–63: test_mixture_oversampling — Task contracts
- L66–70: test_hub_dataset_rows — Task datasets
- L73–81: test_hub_dataset_shuffle_matches_numpy — Task datasets
- L84–88: test_render_mc_letter_binding — Task contracts

### tests/test_tokenizer.py — primary: BPE tokenizer
- L1–10: import — BPE tokenizer
- L12–18: CORPUS — BPE tokenizer
- L21–24: tokenizer — BPE tokenizer
- L27–28: test_vocab_size — BPE tokenizer
- L31–34: test_encode_decode_roundtrip — BPE tokenizer
- L37–44: test_special_tokens — BPE tokenizer
- L47–51: test_encode_prepend_append — BPE tokenizer
- L54–58: test_encode_batch — BPE tokenizer
- L61–79: test_render_conversation_masks — Conversation formatting
- L82–92: test_render_conversation_system_message_merged — Conversation formatting
- L95–114: test_render_conversation_tool_parts — Conversation formatting
- L117–123: test_render_conversation_truncation — Conversation formatting
- L126–136: test_render_for_completion — Conversation formatting

## Residual dependency ordering exceptions

None among mapped references.

## Unresolved internal imports

None recorded.

## Replay phases

- Project setup: 10 coordinates
- Runtime and data foundations: 62 coordinates
- Model and accelerated computation: 71 coordinates
- Checkpointing and inference: 38 coordinates
- Evaluation tasks and contracts: 76 coordinates
- Tokenizer training and evaluation: 48 coordinates
- Base model training and evaluation: 111 coordinates
- Chat training, evaluation and inference: 138 coordinates
- Research and development: 6 coordinates
- Verification: 93 coordinates
- Experiment workflows: 44 coordinates
- Research and development: 65 coordinates

## All included files

| File | Blocks | Layer | Primary domain | Pinned blob |
|---|---:|---|---|---|
| nanochat/checkpoint_manager.py | 14 | Runtime library | Checkpoints | bafcdeec05b7965fd194dbab5295ce7965ff8099 |
| nanochat/common.py | 27 | Runtime library | Compute setup | 1310ddf2986f9b541b677c155603201ca61f6743 |
| nanochat/core_eval.py | 12 | Runtime library | Benchmark evaluation | f3c9a9f1f0f7e99abbe83d380913d07a3c0429ad |
| nanochat/dataloader.py | 4 | Data module | Data packing | 4cb227966c98febd72b4da27b5c1a6605ce8eb55 |
| nanochat/dataset.py | 7 | Data module | Dataset acquisition | fffe722ef17ccff47d3117e69dd13a1dce9b0167 |
| nanochat/engine.py | 19 | Runtime library | Generation engine | 9680d830fa8ebcd5d365482dc85eaec576757997 |
| nanochat/execution.py | 5 | Runtime library | Code execution | e6e93685b7996dfbd54ea494c2cfcf6ad44d9c2c |
| nanochat/flash_attention.py | 11 | Model implementation | Flash Attention | 7412b91a7bbbe4ad81bd022621459ff246bbdc86 |
| nanochat/fp8.py | 13 | Model implementation | FP8 computation | f9bf8d53b1aed9ec9bfc55a84c6d22c8c2c1d0de |
| nanochat/gpt.py | 33 | Model implementation | Transformer model | 1e89378b1ae4fcba97462960b5a11695b1fe6a8e |
| nanochat/loss_eval.py | 2 | Runtime library | Loss evaluation | 5a556e6c2c8f4409b04d3dba08f487d1fed176a5 |
| nanochat/optim.py | 12 | Model implementation | Distributed optimizer | 45d8c01581f2548157c5ec2832a066da7d7cf812 |
| nanochat/tokenizer.py | 24 | Data module | BPE tokenizer | 36880f58dc168e45d947313739b697304a4e00ed |
| scripts/base_eval.py | 6 | CLI / training script | Benchmark evaluation | d9bf021c3a4fcbdf9bcba06e66205109e8cd98d2 |
| scripts/base_train.py | 105 | CLI / training script | Base training | d1af271a4fd70411dd844d4bc7f46a3ce068f730 |
| scripts/chat_cli.py | 22 | CLI / training script | Command-line chat | 2bcc8aad95741869be870d178202eae64467aa40 |
| scripts/chat_eval.py | 5 | CLI / training script | Chat evaluation | 11181023ff005f9ef682590d293d4f8066b422dd |
| scripts/chat_rl.py | 43 | CLI / training script | Reinforcement learning | 91f17f51063598bd4570b12304a01dd3a7cd25c2 |
| scripts/chat_sft.py | 68 | CLI / training script | Supervised fine-tuning | 86a9e6fb766754513ec575e1d27c3155ba728e6c |
| scripts/infer_bench.py | 6 | CLI / training script | Inference performance | 0d44b81f368b0131a88097325c8b8cf1fbfb7117 |
| scripts/tok_eval.py | 22 | CLI / training script | Tokenizer evaluation | 886d939ff751488c1039ced086bbecb87dd24a82 |
| scripts/tok_train.py | 26 | CLI / training script | BPE tokenizer | 13d8f85d31ccfbe95abb07c66518f7592c61cd98 |
| tasks/common.py | 25 | Benchmark task | Task contracts | 5f89c7f9d8b837d36e0e6a1c687afb3a74d72019 |
| tasks/arc.py | 7 | Benchmark task | Task datasets | 71844dc493cbbb41aec69d91e240159e7db323a8 |
| tasks/gsm8k.py | 10 | Benchmark task | Task datasets | 7f80ed8294fb95059dd6d27b83e9855ed41a7575 |
| tasks/humaneval.py | 9 | Benchmark task | Task datasets | 6c8083ec0bccda4aeea0308be1c151e0a10335e5 |
| tasks/mmlu.py | 8 | Benchmark task | Task datasets | f0d5cfbda732a695cd10691a875df964a1a1c81a |
| tasks/smoltalk.py | 5 | Benchmark task | Task datasets | 9962ccdec23f4a43bbdb97bca861efe01b933711 |
| tests/test_attention_fallback.py | 25 | Testing | Flash Attention | 28d3c1ed17e60621e42482d51c5dd11242974491 |
| tests/test_engine.py | 21 | Testing | Generation engine | 784ffcb959ca1a25348dcd25efa287b6fe37aebe |
| tests/test_execution.py | 11 | Testing | Code execution | 1a9c47425aa6380d87b503d37f8f0d2c3d043fe7 |
| tests/test_optim.py | 11 | Testing | Distributed optimizer | 7337647e4f2418267dd7365b7179aaaa20eb6d10 |
| tests/test_tasks.py | 12 | Testing | Task contracts | bfc228f1b4e3b28468491b915a6dfa73f7b6fca3 |
| tests/test_tokenizer.py | 13 | Testing | BPE tokenizer | be0d992292738d3a07d31e769a9a1a1aa75edd70 |
| runs/miniseries.sh | 13 | Shell workflow | Training workflows | 01c4459dfa3e0d288f4a954c4a0bbdc2c120e9d5 |
| runs/runcpu.sh | 5 | Shell workflow | Training workflows | c4c3f6dc1856f01c8cef600fb0b7a07238d7678e |
| runs/scaling_laws.sh | 11 | Shell workflow | Training workflows | 0e0b6008f78a029be8fa82208ef5c04fcf462aa7 |
| runs/speedrun.sh | 15 | Shell workflow | Training workflows | 132b96805fc72f6617ffe8b0c120c481cb1d833f |
| .gitignore | 1 | Repository settings | Project setup | 3e9282401c3b9d6d15b761abfe004f9ef486c010 |
| .python-version | 1 | Repository settings | Project setup | c8cfe3959183f8e9a50f83f54cd723f2dc9c252d |
| pyproject.toml | 8 | Configuration | Project setup | 8ad0f8bdbca04044609160f4f4d51b178850ec72 |
| dev/repackage_data_reference.py | 14 | Development tool | Reference data preparation | f2bb6c9c48e56624cf707a22034b82c646c862d7 |
| dev/estimate_gpt3_core.ipynb | 39 | Research notebook | Compute estimation | ce232e037cbda120a8640a0537028ad41038db56 |
| dev/scaling_analysis.ipynb | 12 | Research notebook | Scaling experiments | 6a95448e9a083ae4897f2a7213aa797b3c3af821 |

## Saved progress migration

Version 1 replay prefixes map to the smallest version 2 prefix containing every previously introduced event. All 807 prefixes checked; maximum additional events revealed: 392. Stable source IDs are unchanged.
