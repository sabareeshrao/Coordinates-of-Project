# nanoGPT coordinate IDE — coverage

Upstream: https://github.com/karpathy/nanoGPT/tree/3adf61e154c3fe3fca428ad6bc3818b27a3b8291

- Tracked files: 26
- Included: 19 original text files (15 Python scripts, 2 notebooks, 2 repository settings).
- Excluded: 2 image assets, 4 README files (documentation rather than implementation), LICENSE (retained separately as attribution).
- 140 coordinates, 19 creation steps, 159 total replay events, 17 functional domains, 67 directed static references.
- Python extraction: reviewed, project-specific non-overlapping source ranges, not AST-based. Training loop and initialization branches split into meaningful non-overlapping logical sections. All nonblank Python/config source lines covered. Notebook coordinates map to original JSON source-array ranges of nonempty code cells, not notebook outputs or Markdown. Editor displays original notebook JSON (not a Jupyter renderer).
- Every source snapshot is pinned; original file paths and exact line ranges retained. Descriptions are code-derived.
- Static links use explicit imports, class definitions/containment, same-file function references, model constructor and receiver patterns; dynamic Python dispatch, external dependencies and unresolved references are not mapped exhaustively. Not a runtime call graph.
- Replay is reconstructed file-by-file, not original authoring chronology or actual execution order.
- Files with multiple domains appear once in explorer; optional boundary groups use primary file domain and colored membership dots. Scoped canvas shows only selected domain's blocks from each relevant file.

## Domain counts

| Domain | Blocks |
|---|---:|
| Model architecture | 9 |
| Attention | 3 |
| Neural layers | 9 |
| Tokenization | 13 |
| Data preparation | 13 |
| Batch processing | 4 |
| Configuration | 17 |
| Training | 4 |
| Optimization | 8 |
| Distributed computing | 5 |
| Checkpoints | 4 |
| Pretrained models | 3 |
| Inference | 4 |
| Evaluation | 3 |
| Performance | 13 |
| Monitoring | 4 |
| Research | 24 |

## Source files

| File | Blocks | Primary domain | Blob SHA |
|---|---:|---|---|
| .gitattributes | 1 | Configuration | b2d461810955a6a601f9f743cf744215da557e27 |
| .gitignore | 1 | Configuration | cc343fe0b324ad5d784d0c47bfa3d63f324b08db |
| configurator.py | 2 | Configuration | a8bba9599537cbb34b378399a077b525a87d497f |
| model.py | 24 | Model architecture | c698f8b60129d793494de058b0dd4e318c0dcb5e |
| data/shakespeare_char/prepare.py | 11 | Data preparation | 9fd1621d55b2e0fd268ca1a79cf3b056ed23d16b |
| data/shakespeare/prepare.py | 5 | Data preparation | bda25b139f41f66ef95282337d21d820bc252636 |
| data/openwebtext/prepare.py | 7 | Data preparation | 2a9b9752b7f4626c29cb02c83d33e591831ab1c8 |
| config/train_shakespeare_char.py | 1 | Configuration | 41c81dfb4ea48523199e774ff1f309d9ab1a1181 |
| config/train_gpt2.py | 1 | Configuration | 8f192732ac7a15b1696ca2f61bce7985e36efc37 |
| config/finetune_shakespeare.py | 1 | Configuration | 148a4c4fa314f489ecd5629653cc710abd2cd795 |
| config/eval_gpt2.py | 1 | Configuration | 53978cb9e2408c9172d4b482afbd48784c3f8b27 |
| config/eval_gpt2_medium.py | 1 | Configuration | 9d0db116d1b5876457b286e98d02c69f12d12899 |
| config/eval_gpt2_large.py | 1 | Configuration | 4cbeaeff29e1be57088b0baa446899b750caf224 |
| config/eval_gpt2_xl.py | 1 | Configuration | 1bae34f9f1d752c4b13d9f8b428a104426818553 |
| train.py | 39 | Training | de5785051050d64bbda37a4964c2c079f0739b2b |
| sample.py | 10 | Inference | d25d6e0861388217c01c2f4284810ee39faa40a2 |
| bench.py | 9 | Performance | 09d574a5b8e6360af60ac17449ba8f01c1abf5e1 |
| transformer_sizing.ipynb | 9 | Research | 43262add3ba64c68b3b211a4a8adad6d183cac50 |
| scaling_laws.ipynb | 15 | Research | 946ea831dc721647126b76f20ed2d423a6a86106 |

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
