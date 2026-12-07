# nanoGPT coordinate IDE — coverage

Display titles are simplified for learning; stable internal domain IDs, assignments, colors and replay data are unchanged.

Upstream: https://github.com/karpathy/nanoGPT/tree/3adf61e154c3fe3fca428ad6bc3818b27a3b8291

- Tracked files: 26
- Included: 19 original text files (15 Python scripts, 2 notebooks, 2 repository settings).
- Excluded: 2 image assets, 4 README files (documentation rather than implementation), LICENSE (retained separately as attribution).
- 140 coordinates, 19 creation steps, 159 total replay events, 17 functional domains, 67 directed static references.
- Python extraction: reviewed, project-specific non-overlapping source ranges, not AST-based. Training loop and initialization branches split into meaningful non-overlapping logical sections. All nonblank Python/config source lines covered. Notebook coordinates map to original JSON source-array ranges of nonempty code cells, not notebook outputs or Markdown. Editor displays original notebook JSON (not a Jupyter renderer).
- Every source snapshot is pinned; original file paths and exact line ranges retained. Descriptions are code-derived.
- Static links use explicit imports, class definitions/containment, same-file function references, model constructor and receiver patterns; dynamic Python dispatch, external dependencies and unresolved references are not mapped exhaustively. Not a runtime call graph.
- Replay v2 follows a reviewed block-level dependency-informed learning plan, revisiting files when required. It is not original authoring chronology or actual execution order.
- Files with multiple domains appear once in explorer; optional boundary groups use primary file domain and colored membership dots. Scoped canvas shows only selected domain's blocks from each relevant file.

## Domain counts

| Domain | Blocks |
|---|---:|
| GPT Model | 9 |
| Attention Mechanism | 3 |
| Neural Network Layers | 9 |
| Text Tokenization | 13 |
| Training Data Preparation | 13 |
| Training Batches | 4 |
| Model & Training Settings | 17 |
| Model Training | 4 |
| Learning & Optimization | 8 |
| Multi-GPU Training | 5 |
| Save & Resume Training | 4 |
| Pretrained Model Loading | 3 |
| Text Generation | 4 |
| Model Evaluation | 3 |
| Performance Optimization | 13 |
| Training Monitoring | 4 |
| Model Research & Scaling | 24 |

## Source files

| File | Blocks | Primary domain | Blob SHA |
|---|---:|---|---|
| .gitattributes | 1 | Model & Training Settings | b2d461810955a6a601f9f743cf744215da557e27 |
| .gitignore | 1 | Model & Training Settings | cc343fe0b324ad5d784d0c47bfa3d63f324b08db |
| configurator.py | 2 | Model & Training Settings | a8bba9599537cbb34b378399a077b525a87d497f |
| model.py | 24 | GPT Model | c698f8b60129d793494de058b0dd4e318c0dcb5e |
| data/shakespeare_char/prepare.py | 11 | Training Data Preparation | 9fd1621d55b2e0fd268ca1a79cf3b056ed23d16b |
| data/shakespeare/prepare.py | 5 | Training Data Preparation | bda25b139f41f66ef95282337d21d820bc252636 |
| data/openwebtext/prepare.py | 7 | Training Data Preparation | 2a9b9752b7f4626c29cb02c83d33e591831ab1c8 |
| config/train_shakespeare_char.py | 1 | Model & Training Settings | 41c81dfb4ea48523199e774ff1f309d9ab1a1181 |
| config/train_gpt2.py | 1 | Model & Training Settings | 8f192732ac7a15b1696ca2f61bce7985e36efc37 |
| config/finetune_shakespeare.py | 1 | Model & Training Settings | 148a4c4fa314f489ecd5629653cc710abd2cd795 |
| config/eval_gpt2.py | 1 | Model & Training Settings | 53978cb9e2408c9172d4b482afbd48784c3f8b27 |
| config/eval_gpt2_medium.py | 1 | Model & Training Settings | 9d0db116d1b5876457b286e98d02c69f12d12899 |
| config/eval_gpt2_large.py | 1 | Model & Training Settings | 4cbeaeff29e1be57088b0baa446899b750caf224 |
| config/eval_gpt2_xl.py | 1 | Model & Training Settings | 1bae34f9f1d752c4b13d9f8b428a104426818553 |
| train.py | 39 | Model Training | de5785051050d64bbda37a4964c2c079f0739b2b |
| sample.py | 10 | Text Generation | d25d6e0861388217c01c2f4284810ee39faa40a2 |
| bench.py | 9 | Performance Optimization | 09d574a5b8e6360af60ac17449ba8f01c1abf5e1 |
| transformer_sizing.ipynb | 9 | Model Research & Scaling | 43262add3ba64c68b3b211a4a8adad6d183cac50 |
| scaling_laws.ipynb | 15 | Model Research & Scaling | 946ea831dc721647126b76f20ed2d423a6a86106 |

## Exclusions
- assets/gpt2_124M_loss.png
- assets/nanogpt.jpg
- README.md
- data/openwebtext/readme.md
- data/shakespeare/readme.md
- data/shakespeare_char/readme.md
- LICENSE

## Verification

- Complete application initialized in a simulated DOM/canvas without errors.
- All 19 file creation, first-block introduction, and rewind cases passed.
- All 140 coordinate IDs are unique and excerpts match the pinned source ranges.
- Scoped multi-domain selection, GPT.generate → GPT.forward static evidence, independent connection navigation, origin restoration, final counts, and Python multiline string/comment termination passed.
- Real-browser layout, clipboard and actual GitHub Pages deployment were not independently verified.

## Dependency-informed replay v2

| Phase | Steps |
|---|---:|
| Repository foundations | 1–4 |
| Data and tokenization | 5–30 |
| GPT architecture and forward pass | 31–51 |
| Training settings and overrides | 52–78 |
| Training setup, optimization and evaluation | 79–111 |
| Inference and generation | 112–123 |
| Benchmarking | 124–133 |
| Research and scaling laws | 134–159 |

- All 67 mapped directed references checked: 17 class-header containment relationships follow header-before-method order; 50 other static references follow prerequisite-before-consumer order. Zero violations among these mapped relationships. The misleading configurator self-link from its docstring was removed; the weight-initialization callback link was added.
- 133 additional reviewed prerequisite and source-reading-order constraints validated. See replay-plan.js for the complete plan and reasons. These are not an exhaustive Python dependency graph.
- GPT parameter counting is taught before the constructor that calls it, but at runtime it requires initialized transformer state; no execution-order claim. Training evaluation and checkpoint branches precede the first gradient update because that is how the actual loop is written. Presets, pretrained initialization and distributed paths are conditional, not compulsory runtime prerequisites.
- Saved v1 progress migrates to the smallest v2 prefix containing every previously introduced event. This may reveal additional prerequisites; selection IDs stay stable. Restart begins at the new step 0.
- Original source lines, coordinate IDs, file layout, block/domain counts and source snapshots unchanged. No changes to PetClinic.

## Complete v2 replay

| Step | Phase | Source | Block |
|---:|---|---|---|
| 1 | Repository foundations | .gitattributes | Create file |
| 2 | Repository foundations | .gitattributes:1–3 | Repository settings |
| 3 | Repository foundations | .gitignore | Create file |
| 4 | Repository foundations | .gitignore:1–12 | Repository settings |
| 5 | Data and tokenization | data/shakespeare_char/prepare.py | Create file |
| 6 | Data and tokenization | data/shakespeare_char/prepare.py:1–10 | Imports |
| 7 | Data and tokenization | data/shakespeare_char/prepare.py:12–17 | Download dataset |
| 8 | Data and tokenization | data/shakespeare_char/prepare.py:19–21 | Read text |
| 9 | Data and tokenization | data/shakespeare_char/prepare.py:23–27 | Character vocabulary |
| 10 | Data and tokenization | data/shakespeare_char/prepare.py:29–31 | Character mappings |
| 11 | Data and tokenization | data/shakespeare_char/prepare.py:32–33 | encode() |
| 12 | Data and tokenization | data/shakespeare_char/prepare.py:34–35 | decode() |
| 13 | Data and tokenization | data/shakespeare_char/prepare.py:37–40 | Split dataset |
| 14 | Data and tokenization | data/shakespeare_char/prepare.py:42–46 | Encode splits |
| 15 | Data and tokenization | data/shakespeare_char/prepare.py:48–52 | Export token files |
| 16 | Data and tokenization | data/shakespeare_char/prepare.py:54–68 | Save vocabulary metadata |
| 17 | Data and tokenization | data/shakespeare/prepare.py | Create file |
| 18 | Data and tokenization | data/shakespeare/prepare.py:1–4 | Imports |
| 19 | Data and tokenization | data/shakespeare/prepare.py:6–11 | Download dataset |
| 20 | Data and tokenization | data/shakespeare/prepare.py:13–17 | Read and split text |
| 21 | Data and tokenization | data/shakespeare/prepare.py:19–24 | BPE tokenization |
| 22 | Data and tokenization | data/shakespeare/prepare.py:26–33 | Export token files |
| 23 | Data and tokenization | data/openwebtext/prepare.py | Create file |
| 24 | Data and tokenization | data/openwebtext/prepare.py:1–8 | Imports |
| 25 | Data and tokenization | data/openwebtext/prepare.py:10–17 | Workers |
| 26 | Data and tokenization | data/openwebtext/prepare.py:19–19 | GPT-2 encoder |
| 27 | Data and tokenization | data/openwebtext/prepare.py:21–40 | Load and split OpenWebText |
| 28 | Data and tokenization | data/openwebtext/prepare.py:42–48 | process() |
| 29 | Data and tokenization | data/openwebtext/prepare.py:50–56 | Tokenize splits |
| 30 | Data and tokenization | data/openwebtext/prepare.py:58–81 | Write token arrays |
| 31 | GPT architecture and forward pass | model.py | Create file |
| 32 | GPT architecture and forward pass | model.py:1–16 | Imports |
| 33 | GPT architecture and forward pass | model.py:108–116 | GPTConfig |
| 34 | GPT architecture and forward pass | model.py:18–19 | LayerNorm |
| 35 | GPT architecture and forward pass | model.py:21–24 | LayerNorm.__init__() |
| 36 | GPT architecture and forward pass | model.py:26–27 | LayerNorm.forward() |
| 37 | GPT architecture and forward pass | model.py:29–29 | CausalSelfAttention |
| 38 | GPT architecture and forward pass | model.py:31–50 | CausalSelfAttention.__init__() |
| 39 | GPT architecture and forward pass | model.py:52–76 | CausalSelfAttention.forward() |
| 40 | GPT architecture and forward pass | model.py:78–78 | MLP |
| 41 | GPT architecture and forward pass | model.py:80–85 | MLP.__init__() |
| 42 | GPT architecture and forward pass | model.py:87–92 | MLP.forward() |
| 43 | GPT architecture and forward pass | model.py:94–94 | Block |
| 44 | GPT architecture and forward pass | model.py:96–101 | Block.__init__() |
| 45 | GPT architecture and forward pass | model.py:103–106 | Block.forward() |
| 46 | GPT architecture and forward pass | model.py:118–118 | GPT |
| 47 | GPT architecture and forward pass | model.py:162–168 | GPT._init_weights() |
| 48 | GPT architecture and forward pass | model.py:150–160 | GPT.get_num_params() |
| 49 | GPT architecture and forward pass | model.py:120–148 | GPT.__init__() |
| 50 | GPT architecture and forward pass | model.py:170–193 | GPT.forward() |
| 51 | GPT architecture and forward pass | model.py:195–204 | GPT.crop_block_size() |
| 52 | Training settings and overrides | train.py | Create file |
| 53 | Training settings and overrides | train.py:1–33 | Imports |
| 54 | Training settings and overrides | train.py:34–41 | I/O settings |
| 55 | Training settings and overrides | train.py:42–45 | Logging settings |
| 56 | Training settings and overrides | train.py:46–50 | Batch settings |
| 57 | Training settings and overrides | train.py:51–56 | Model settings |
| 58 | Training settings and overrides | train.py:57–63 | Optimizer settings |
| 59 | Training settings and overrides | train.py:64–68 | Learning-rate settings |
| 60 | Training settings and overrides | train.py:69–72 | Distributed settings |
| 61 | Training settings and overrides | train.py:73–75 | Precision and compilation |
| 62 | Training settings and overrides | configurator.py | Create file |
| 63 | Training settings and overrides | configurator.py:1–18 | Imports |
| 64 | Training settings and overrides | configurator.py:20–47 | Apply configuration overrides |
| 65 | Training settings and overrides | config/train_shakespeare_char.py | Create file |
| 66 | Training settings and overrides | config/train_shakespeare_char.py:1–37 | Experiment preset |
| 67 | Training settings and overrides | config/train_gpt2.py | Create file |
| 68 | Training settings and overrides | config/train_gpt2.py:1–25 | Experiment preset |
| 69 | Training settings and overrides | config/finetune_shakespeare.py | Create file |
| 70 | Training settings and overrides | config/finetune_shakespeare.py:1–25 | Experiment preset |
| 71 | Training settings and overrides | config/eval_gpt2.py | Create file |
| 72 | Training settings and overrides | config/eval_gpt2.py:1–8 | Experiment preset |
| 73 | Training settings and overrides | config/eval_gpt2_medium.py | Create file |
| 74 | Training settings and overrides | config/eval_gpt2_medium.py:1–8 | Experiment preset |
| 75 | Training settings and overrides | config/eval_gpt2_large.py | Create file |
| 76 | Training settings and overrides | config/eval_gpt2_large.py:1–8 | Experiment preset |
| 77 | Training settings and overrides | config/eval_gpt2_xl.py | Create file |
| 78 | Training settings and overrides | config/eval_gpt2_xl.py:1–8 | Experiment preset |
| 79 | Training setup, optimization and evaluation | train.py:76–79 | Apply overrides |
| 80 | Training setup, optimization and evaluation | train.py:81–102 | Distributed initialization |
| 81 | Training setup, optimization and evaluation | train.py:104–106 | Process and seed setup |
| 82 | Training setup, optimization and evaluation | train.py:107–112 | Mixed precision setup |
| 83 | Training setup, optimization and evaluation | train.py:114–115 | Dataset location |
| 84 | Training setup, optimization and evaluation | train.py:116–131 | get_batch() |
| 85 | Training setup, optimization and evaluation | train.py:133–135 | Training state defaults |
| 86 | Training setup, optimization and evaluation | train.py:137–144 | Vocabulary metadata |
| 87 | Training setup, optimization and evaluation | train.py:146–158 | Model from scratch |
| 88 | Training setup, optimization and evaluation | train.py:159–181 | Resume model |
| 89 | Training setup, optimization and evaluation | model.py:206–261 | GPT.from_pretrained() |
| 90 | Training setup, optimization and evaluation | train.py:182–188 | Pretrained initialization |
| 91 | Training setup, optimization and evaluation | train.py:189–193 | Crop and place model |
| 92 | Training setup, optimization and evaluation | train.py:195–196 | Gradient scaler |
| 93 | Training setup, optimization and evaluation | model.py:263–287 | GPT.configure_optimizers() |
| 94 | Training setup, optimization and evaluation | train.py:198–202 | Optimizer initialization |
| 95 | Training setup, optimization and evaluation | train.py:204–208 | Compile model |
| 96 | Training setup, optimization and evaluation | train.py:210–212 | Wrap DDP |
| 97 | Training setup, optimization and evaluation | train.py:214–228 | estimate_loss() |
| 98 | Training setup, optimization and evaluation | train.py:230–242 | get_lr() |
| 99 | Training setup, optimization and evaluation | model.py:289–303 | GPT.estimate_mfu() |
| 100 | Training setup, optimization and evaluation | train.py:244–247 | Initialize logging |
| 101 | Training setup, optimization and evaluation | train.py:249–255 | Training loop entry |
| 102 | Training setup, optimization and evaluation | train.py:257–260 | Update learning rate |
| 103 | Training setup, optimization and evaluation | train.py:262–265 | Evaluate losses |
| 104 | Training setup, optimization and evaluation | train.py:266–273 | Log evaluation metrics |
| 105 | Training setup, optimization and evaluation | train.py:274–286 | Save checkpoint |
| 106 | Training setup, optimization and evaluation | train.py:287–288 | Evaluation-only exit |
| 107 | Training setup, optimization and evaluation | train.py:290–305 | Forward and backward |
| 108 | Training setup, optimization and evaluation | train.py:306–314 | Optimizer update |
| 109 | Training setup, optimization and evaluation | train.py:316–329 | Iteration metrics |
| 110 | Training setup, optimization and evaluation | train.py:331–333 | Training termination |
| 111 | Training setup, optimization and evaluation | train.py:335–336 | Distributed cleanup |
| 112 | Inference and generation | model.py:305–330 | GPT.generate() |
| 113 | Inference and generation | sample.py | Create file |
| 114 | Inference and generation | sample.py:1–9 | Imports |
| 115 | Inference and generation | sample.py:11–24 | Sampling settings |
| 116 | Inference and generation | sample.py:26–32 | Inference runtime |
| 117 | Inference and generation | sample.py:34–46 | Load checkpoint |
| 118 | Inference and generation | sample.py:47–49 | Load GPT-2 |
| 119 | Inference and generation | sample.py:51–52 | Model inference setup |
| 120 | Inference and generation | sample.py:53–54 | Compile for sampling |
| 121 | Inference and generation | sample.py:56–74 | Tokenizer selection |
| 122 | Inference and generation | sample.py:76–81 | Encode prompt |
| 123 | Inference and generation | sample.py:83–89 | Generate samples |
| 124 | Benchmarking | bench.py | Create file |
| 125 | Benchmarking | bench.py:1–9 | Imports |
| 126 | Benchmarking | bench.py:11–22 | Benchmark settings |
| 127 | Benchmarking | bench.py:24–30 | Runtime setup |
| 128 | Benchmarking | bench.py:32–48 | Benchmark batch source |
| 129 | Benchmarking | bench.py:50–58 | Benchmark model |
| 130 | Benchmarking | bench.py:60–60 | Benchmark optimizer |
| 131 | Benchmarking | bench.py:62–64 | Compile benchmark model |
| 132 | Benchmarking | bench.py:66–94 | Profile training |
| 133 | Benchmarking | bench.py:96–117 | Measure throughput |
| 134 | Research and scaling laws | transformer_sizing.ipynb | Create file |
| 135 | Research and scaling laws | transformer_sizing.ipynb:18–20 | Cell 2 |
| 136 | Research and scaling laws | transformer_sizing.ipynb:27–42 | Cell 3 |
| 137 | Research and scaling laws | transformer_sizing.ipynb:74–117 | Cell 4 · params |
| 138 | Research and scaling laws | transformer_sizing.ipynb:134–143 | Cell 5 |
| 139 | Research and scaling laws | transformer_sizing.ipynb:166–169 | Cell 7 |
| 140 | Research and scaling laws | transformer_sizing.ipynb:214–259 | Cell 10 · flops |
| 141 | Research and scaling laws | transformer_sizing.ipynb:274–288 | Cell 11 · palm_flops |
| 142 | Research and scaling laws | transformer_sizing.ipynb:311–323 | Cell 13 |
| 143 | Research and scaling laws | transformer_sizing.ipynb:346–356 | Cell 15 |
| 144 | Research and scaling laws | scaling_laws.ipynb | Create file |
| 145 | Research and scaling laws | scaling_laws.ipynb:16–21 | Cell 2 |
| 146 | Research and scaling laws | scaling_laws.ipynb:49–70 | Cell 4 · gpt_params |
| 147 | Research and scaling laws | scaling_laws.ipynb:85–104 | Cell 6 · chinchilla_params |
| 148 | Research and scaling laws | scaling_laws.ipynb:122–128 | Cell 7 |
| 149 | Research and scaling laws | scaling_laws.ipynb:147–152 | Cell 8 |
| 150 | Research and scaling laws | scaling_laws.ipynb:177–216 | Cell 11 · chinchilla_flops |
| 151 | Research and scaling laws | scaling_laws.ipynb:369–415 | Cell 12 |
| 152 | Research and scaling laws | scaling_laws.ipynb:461–495 | Cell 15 · L |
| 153 | Research and scaling laws | scaling_laws.ipynb:539–560 | Cell 17 |
| 154 | Research and scaling laws | scaling_laws.ipynb:588–606 | Cell 19 |
| 155 | Research and scaling laws | scaling_laws.ipynb:625–637 | Cell 20 |
| 156 | Research and scaling laws | scaling_laws.ipynb:662–690 | Cell 23 |
| 157 | Research and scaling laws | scaling_laws.ipynb:705–713 | Cell 24 |
| 158 | Research and scaling laws | scaling_laws.ipynb:731–743 | Cell 25 |
| 159 | Research and scaling laws | scaling_laws.ipynb:758–762 | Cell 26 |

## v2 verification

- Simulated all 159 forward and all 159 reverse replay steps, checking selection, active file, code-block count, introduced-file count and empty-file editor state.
- Verified multi-domain scope, directional reference, independent connection navigation and origin restoration.
- Verified v2 saved-session restoration and all 160 v1 prefix mappings (including actual restoration of old step 32 to new step 112), and simulated browser Back/Forward.
- All 140 coordinate IDs and exact source excerpts remain unchanged.
- No real-browser visual verification or deployment confirmation.

## Stepwise editor v3

- Default-on Build stepwise toggle in editor toolbar. ON displays introduced ranges in original source order and preserves original line numbers, with no blank vertical space for hidden future rows; OFF restores full source and selected range highlighting.
- Previous and step jumps recalculate visible code; file creation remains empty; explicitly selected future blocks are grey previews and do not advance replay. Copy Built excludes preview blocks. Notebook JSON metadata/outputs remain available in full-source mode, not as built coordinates.
- The display preference is local and separate from history/replay. No changes to the 159-step order or source IDs.

### v3 verification

- Simulated all 159 forward and 159 reverse steps; checked actual row visibility, original line numbers, selected range and empty creation state.
- Verified default ON, explicit future preview without replay advancement, exact built-only clipboard content, full-source toggle and clipboard, persisted preference and stable selection/step.
- All 17 non-notebook files match the original source exactly after completion. Notebooks show mapped code cells in build mode; full source includes metadata and outputs.
- Live-browser layout and GitHub Pages deployment remain unverified.

## Inline block copy v4

- A compact icon-only copy control follows the selected block's visible top-right corner in either editor mode, including future previews. It copies the exact original excerpt, shows brief icon feedback, and never advances replay or changes selection. Empty files and offscreen selections have no inline button. No additional toolbar row or code-line spacing.

### v4 verification

- Simulated all 159 replay steps; all 140 selected block copy actions produced exact original excerpts without changing step or selection. All 19 creation steps hid the icon.
- Verified scroll anchoring, offscreen hiding, both editor modes, future previews, clipboard failure feedback and restart using simulated DOM geometry and clipboard. Actual browser layout and clipboard permissions remain unverified.

## Latest editor refinements

- Copy icon inset increased from 1px to 4px; icon height is constrained to the visible highlight so even single-line selections fit. Added Close all tabs next to the tab strip, disabled with no tabs. Closing all clears active file/selection and exits Connections mode while preserving replay step and introduced files. Back/Forward, reload and continued replay verified in simulated DOM.
- All selected block positions checked in simulation (641 PetClinic, 140 nanoGPT); exact clipboard content checked on reopening a linked block. Live-browser geometry and deployment remain unverified.

## v7 presentation parity

All 17 domain descriptions and 140 block comments use beginner-friendly wording. Five architectural sections, default-on Auto-expand, compact mode and yellow dashed empty file markers match GradStudio and PetClinic. The 19 original files, 140 coordinates, 159 events, source snapshots, domain IDs, colors and replay plan are unchanged. Checked 3190 forward/reverse layout states, 380 empty file markers, 380 first-block transitions and 1590 deterministic rewind states across five widths and both toggle modes. Notebook rendering and dependency limitations remain unchanged. Live browser verification is separate.
