# nanoGPT adaptation

Read ../AGENTS.md first. This project uses block-level functional domain membership; file rows are unique and primary domain boundary groups include membership dots for mixed files. The pinned reviewed source-range manifest and coverage report document extraction and limitations. Do not alter upstream nanoGPT or the PetClinic application.

## Replay v2

Use replay-plan.js for the reviewed block-level order, independent of source-file and layout order. Validate uniqueness, all 19 file-creation events, static direction (invert containment for teaching purposes), additional prerequisite constraints and saved-prefix migration. Explain conditional paths and runtime/learning differences; never invent historical chronology.

## Stepwise editor v3

Default Build stepwise ON. Show only introduced source ranges in original file order, with original line numbers and blank separators; future rows occupy no space. Explicit future selection previews only that block without advancing replay. OFF shows full original source and preserves highlighting. The dedicated file-creation event remains empty in either mode. The display preference is stored independently of replay/history. Copy Built copies introduced ranges only, excluding future previews; Copy File in full-source mode copies original text. Notebook metadata and outputs are not built coordinates and remain available in full-source mode.
