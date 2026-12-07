# GradStudio 2.0 Code Coordinate IDE — v4

Pinned source: https://github.com/sabareeshrao/Gradstudio-2.0/tree/9781cc63394d900dac906166fa5df15f3636f778

Scope: content-delivery infrastructure only. Educational pages, subject examples and synthetic lesson fixtures are excluded. This is not the main GradStudio application or original Git chronology.

## Inventory

- 453 tracked files; 39 included; 414 excluded.
- 22 functional domains; 237 non-overlapping coordinates; 39 file-creation events; 276 replay steps.
- 187 directed static references; 538 mapped prerequisite constraints; 0 violations.
- Extraction: reviewed source-line partitions for JavaScript, JSON and YAML, not AST/compiler-complete. Whole functions are kept intact, with one predominant domain; test functions follow the functionality they verify. Source blob IDs match the pinned recursive tree. Every nonblank included source line is covered. The plan is a reviewed dependency-checked learning sequence, not runtime order. Files are contiguous for this source revision because all mapped constraints permit it.

## Domain inventory

| Domain | Coordinates | Primary files | Member files |
|---|---:|---:|---:|
| Content Source Discovery and Ingestion | 5 | 0 | 1 |
| Manifest Schema Contracts | 18 | 6 | 9 |
| Content Identity and Hierarchy | 15 | 1 | 2 |
| Publication Lifecycle and Access Metadata | 2 | 0 | 2 |
| Asset and File Path Validation | 12 | 0 | 4 |
| Simulation Code Safety | 12 | 0 | 2 |
| Secret Detection | 6 | 1 | 3 |
| Catalog Compilation | 14 | 3 | 3 |
| Deterministic Builds and Hashing | 14 | 2 | 8 |
| Content Change Tracking | 8 | 2 | 6 |
| Static Bundle Generation | 14 | 3 | 5 |
| Resource Budget Enforcement | 1 | 1 | 1 |
| Artifact Integrity Verification | 13 | 3 | 7 |
| Release Retention and Rollback | 9 | 1 | 5 |
| Content Worker and Request Routing | 7 | 2 | 3 |
| HTTP Response and Cache Management | 3 | 0 | 2 |
| Byte-Range Handling | 3 | 0 | 2 |
| Content Security, CSP and CORS | 7 | 0 | 3 |
| Health and Deployment Verification | 8 | 1 | 5 |
| Automated Browser Appearance Validation | 23 | 4 | 4 |
| Pull Request Validation and Automated Merging | 25 | 6 | 8 |
| Staging Deployment | 18 | 3 | 7 |

Member counts overlap; a file is represented once in the explorer. A zero primary-file count is valid for responsibilities implemented within mixed-domain files.

## Source files and block assignments

| File | Primary domain | Coordinates | Git blob SHA |
|---|---|---:|---|
| `.gitignore` | Deterministic Builds and Hashing | 1 | `59063dd647575828da81efd37d02dfda5a634dca` |
| `package.json` | Pull Request Validation and Automated Merging | 5 | `9012598bc1d453565d3c0e437a4b417c42fd3684` |
| `config/static-assets-policy.json` | Resource Budget Enforcement | 1 | `618ddd96c6ea9ee44735faed79ec34d95b70cafa` |
| `wrangler.jsonc` | Staging Deployment | 3 | `ca0fc765750d60065b1b300ce4db6dcfaa890d17` |
| `schemas/asset-pack-v1.schema.json` | Manifest Schema Contracts | 2 | `b07e2480f1fad7a7ad48d0431e6ecb2a86084b23` |
| `schemas/catalog-v1.schema.json` | Manifest Schema Contracts | 3 | `7580484d9321867c8175b017fd8c8a832987b4de` |
| `schemas/category-v1.schema.json` | Manifest Schema Contracts | 2 | `29feee13c3efd295f927cb4f7535319b76b1192b` |
| `schemas/course-v1.schema.json` | Manifest Schema Contracts | 2 | `0e36e129154a3ed2a2b81d1e0d9b2a64d48cadba` |
| `schemas/section-v1.schema.json` | Manifest Schema Contracts | 2 | `970a7c41242f95f521eb117eca7bbedc06a34dcb` |
| `schemas/simulation-v1.schema.json` | Manifest Schema Contracts | 2 | `b48d98b5cfd25b6ffa92f56ccf73e951f4d3c6ea` |
| `scripts/lib/compiler.mjs` | Catalog Compilation | 29 | `9fbb125e7b3436c3de6748d9c743b19cb22c1bd6` |
| `scripts/lib/static-bundle.mjs` | Static Bundle Generation | 10 | `ac36c773ea71002ddff3b95ab5854bf5228cbd58` |
| `scripts/lib/verify-static-bundle.mjs` | Artifact Integrity Verification | 4 | `4e3b5bb7a960d0d0dd4ecc15662a5e3b9d2dd8d7` |
| `scripts/lib/impact-summary.mjs` | Content Change Tracking | 2 | `cb53626617d7a12c5d549edb2bd47a1869e7997b` |
| `scripts/compile-content.mjs` | Catalog Compilation | 5 | `d404bb0f41d3065f9908aa323d1f7d3ba6bd42f4` |
| `scripts/build-static-bundle.mjs` | Static Bundle Generation | 5 | `1a30256b2d70f3823b3d2d44033fcd8a94bb23f1` |
| `scripts/merge-routine-content-pr.mjs` | Pull Request Validation and Automated Merging | 10 | `5b4aaf6be6dcdc6bbe842f9645718b59ffe579bc` |
| `scripts/run-wrangler-dry-run.mjs` | Staging Deployment | 2 | `a7e4120dd7ceae08cd859d1aac353c0c5a7a6b00` |
| `scripts/scan-repository.mjs` | Secret Detection | 2 | `46633b5f33f649985074331424ada868d7216f20` |
| `scripts/select-appearance-scope.mjs` | Automated Browser Appearance Validation | 4 | `34543c10e5ef5e1897d90d04092b06f034438040` |
| `scripts/verify-appearance.mjs` | Automated Browser Appearance Validation | 8 | `0010332e27de97c33903e9fc1ffae2b9b118e637` |
| `scripts/verify-deployment.mjs` | Health and Deployment Verification | 4 | `6a96cec09b57efbdbb50073be999dbead648342e` |
| `scripts/verify-reproducible.mjs` | Deterministic Builds and Hashing | 3 | `7e1868227f1d70c2dc6ebf355b1ce769963326bb` |
| `scripts/verify-static-bundle.mjs` | Artifact Integrity Verification | 3 | `79b9cd7623559634fab948b8ef584b90459a9eb5` |
| `scripts/write-impact-summary.mjs` | Content Change Tracking | 2 | `6d36d10957056c01b7645ea24b11ff53b5d9387a` |
| `worker/src/index.js` | Content Worker and Request Routing | 13 | `ea7ac073ac752c37700e3befbaced75a1840d792` |
| `.github/workflows/content-appearance.yml` | Automated Browser Appearance Validation | 7 | `0fa431928e40f85770ca15e72b1bf75f9cd80975` |
| `.github/workflows/content-staging.yml` | Staging Deployment | 13 | `1cd90b3f4b1e2b8741ef80969498ef8a1bf6cd0f` |
| `.github/workflows/content-staging-rollback.yml` | Release Retention and Rollback | 10 | `7bc745801a3dbf486ed0740957675148fa3d76b7` |
| `.github/workflows/content-validation.yml` | Pull Request Validation and Automated Merging | 7 | `67005c474bad9b9ddb95619e80817aabb8636268` |
| `.github/workflows/routine-content-auto-merge.yml` | Pull Request Validation and Automated Merging | 3 | `dd30b5ae18aec52a3878c4069b8d67928ee6dac7` |
| `tests/appearance-scope.test.mjs` | Automated Browser Appearance Validation | 4 | `77369bb454e444553e2e658c803d95f4e44d1960` |
| `tests/bundle-verification.test.mjs` | Artifact Integrity Verification | 2 | `9a0528311f7610c74fe6d0c4538f1eb1c138af69` |
| `tests/compiler.test.mjs` | Catalog Compilation | 8 | `ac502fe480dc3d4b85795af8798ad8b9cd0e56fa` |
| `tests/content-worker.test.mjs` | Content Worker and Request Routing | 7 | `c1abb4cb54c02a1f3a113cf543053687b247efc5` |
| `tests/negative.test.mjs` | Content Identity and Hierarchy | 28 | `3c84d340aeaee66267021cbde8d4c0b3877564ef` |
| `tests/routine-merge-policy.test.mjs` | Pull Request Validation and Automated Merging | 2 | `69e9230764107f7259716ee4329f5dbc35abe9e7` |
| `tests/static-bundle.test.mjs` | Static Bundle Generation | 10 | `d832417bcab12d400c90ddc5dee8cd3978cfbd45` |
| `tests/workflow-policy.test.mjs` | Pull Request Validation and Automated Merging | 7 | `0e5f6821e4d51e0387b7fa2949eeb9065d2476a0` |

## Mixed-domain source ranges

### `package.json`

- L1–L6: Deterministic Builds and Hashing — Package identity and module mode
- L7–L15: Pull Request Validation and Automated Merging — Build, test and validation commands
- L16–L18: Deterministic Builds and Hashing — Supported Node runtime
- L19–L22: Manifest Schema Contracts — Locked schema validation dependencies
- L23–L26: Staging Deployment — Wrangler development tooling

### `wrangler.jsonc`

- L1–L12: Content Worker and Request Routing — Local Worker and asset routing settings
- L13–L16: Content Security, CSP and CORS — Local frame ancestor settings
- L17–L47: Staging Deployment — Isolated development and staging environments

### `scripts/lib/compiler.mjs`

- L1–L6: Content Source Discovery and Ingestion — Compiler imports
- L8–L9: Catalog Compilation — Catalog and compiler contract constants
- L10–L12: Content Source Discovery and Ingestion — Manifest kinds and directory naming
- L13–L20: Secret Detection — Credential signature patterns
- L22–L32: Content Source Discovery and Ingestion — walk()
- L34–L40: Deterministic Builds and Hashing — canonicalize()
- L42–L44: Deterministic Builds and Hashing — canonicalJson()
- L46–L48: Deterministic Builds and Hashing — sha256()
- L50–L56: Content Source Discovery and Ingestion — readJson()
- L58–L67: Manifest Schema Contracts — validators()
- L69–L71: Content Source Discovery and Ingestion — manifestFiles()
- L73–L77: Asset and File Path Validation — assertSafeRelative()
- L79–L83: Secret Detection — scanSecrets()
- L85–L87: Manifest Schema Contracts — formatAjv()
- L89–L95: Content Identity and Hierarchy — parentKey()
- L97–L105: Content Identity and Hierarchy — assertUniqueSiblingValues()
- L107–L118: Content Identity and Hierarchy — assertAcyclic()
- L120–L124: Asset and File Path Validation — extractLocalReferences()
- L126–L154: Simulation Code Safety — scanHtml()
- L156–L177: Simulation Code Safety — scanJavaScript()
- L179–L192: Simulation Code Safety — scanCss()
- L194–L198: Simulation Code Safety — scanSvg()
- L200–L227: Asset and File Path Validation — validateAssetPackFiles()
- L229–L277: Asset and File Path Validation — validateSimulationFiles()
- L279–L351: Content Identity and Hierarchy — loadAndValidateContent()
- L353–L360: Catalog Compilation — publicRecord()
- L362–L383: Content Change Tracking — buildImpact()
- L385–L428: Catalog Compilation — compileContent()
- L430–L447: Secret Detection — scanRepositoryContent()

### `scripts/lib/static-bundle.mjs`

- L1–L4: Static Bundle Generation — Bundle builder imports
- L6–L12: Static Bundle Generation — Published schema inventory
- L14–L16: Deterministic Builds and Hashing — sha256()
- L18–L21: Asset and File Path Validation — safeRelative()
- L23–L32: Asset and File Path Validation — safeOutputRoot()
- L34–L41: Artifact Integrity Verification — copyFileVerified()
- L43–L67: Release Retention and Rollback — readPreviousDeployment()
- L69–L84: Release Retention and Rollback — copyRetainedReleases()
- L86–L105: Artifact Integrity Verification — inventory()
- L107–L209: Static Bundle Generation — buildStaticBundle()

### `scripts/lib/verify-static-bundle.mjs`

- L1–L4: Artifact Integrity Verification — Artifact verification imports
- L6–L8: Deterministic Builds and Hashing — sha256()
- L10–L27: Artifact Integrity Verification — inventory()
- L29–L51: Artifact Integrity Verification — verifyStaticBundle()

### `worker/src/index.js`

- L1–L3: Content Worker and Request Routing — Worker endpoint constants
- L5–L9: Content Worker and Request Routing — Worker fetch entrypoint
- L11–L34: Content Worker and Request Routing — handleRequest()
- L36–L61: Health and Deployment Verification — healthResponse()
- L63–L91: Byte-Range Handling — applySingleRange()
- L93–L95: Byte-Range Handling — rangeNotSatisfiable()
- L97–L124: HTTP Response and Cache Management — secureAssetResponse()
- L126–L145: Content Security, CSP and CORS — simulationCsp()
- L147–L159: Content Security, CSP and CORS — parseFrameAncestors()
- L161–L163: Content Security, CSP and CORS — isPublicJsonPath()
- L165–L172: Content Security, CSP and CORS — corsHeaders()
- L174–L179: HTTP Response and Cache Management — json()
- L181–L186: Content Security, CSP and CORS — withCommonHeaders()

### `.github/workflows/content-staging.yml`

- L1–L14: Staging Deployment — Staging triggers and concurrency
- L16–L35: Staging Deployment — Resolve isolated staging gate
- L37–L50: Staging Deployment — Gated staging deployment job
- L51–L67: Staging Deployment — Verify exact main and isolated configuration
- L68–L71: Pull Request Validation and Automated Merging — Install dependencies and validate source
- L72–L93: Release Retention and Rollback — Retrieve prior verified staging bundle
- L94–L98: Static Bundle Generation — Build exact immutable static bundle
- L99–L101: Content Change Tracking — Publish stable-ID change impact
- L102–L103: Staging Deployment — Package Worker without credentials
- L104–L110: Artifact Integrity Verification — Preserve immutable deployment evidence
- L111–L115: Staging Deployment — Recheck remote main before deployment
- L116–L122: Staging Deployment — Deploy only staging Worker
- L123–L129: Health and Deployment Verification — Verify deployed revision and catalog

### `.github/workflows/content-staging-rollback.yml`

- L1–L29: Release Retention and Rollback — Manual rollback inputs, permissions and serialization
- L31–L50: Staging Deployment — Resolve staging environment gate
- L52–L66: Release Retention and Rollback — Gated rollback job and exact source setup
- L67–L85: Release Retention and Rollback — Verify source run and rollback target
- L86–L87: Pull Request Validation and Automated Merging — Install and validate rollback source
- L88–L95: Release Retention and Rollback — Download exact staging artifact
- L96–L102: Artifact Integrity Verification — Verify artifact bytes and provenance
- L103–L114: Staging Deployment — Require isolated non-production configuration
- L115–L123: Staging Deployment — Package and deploy restored staging Worker
- L124–L133: Health and Deployment Verification — Verify restored revision and catalog

### `.github/workflows/content-validation.yml`

- L1–L11: Pull Request Validation and Automated Merging — Credential-free PR validation triggers and permissions
- L13–L22: Pull Request Validation and Automated Merging — Validation job and pinned checkout
- L23–L26: Pull Request Validation and Automated Merging — Install dependencies and run validation
- L27–L28: Static Bundle Generation — Compile actual static asset bundle
- L29–L30: Staging Deployment — Credential-free Worker packaging proof
- L31–L32: Pull Request Validation and Automated Merging — Audit runtime dependencies
- L33–L42: Artifact Integrity Verification — Preserve validation evidence

### `tests/compiler.test.mjs`

- L1–L11: Catalog Compilation — Compiler test imports and fixture setup
- L13–L18: Catalog Compilation — workspace()
- L20–L23: Catalog Compilation — manifest()
- L25–L29: Catalog Compilation — mutateJson()
- L31–L33: Catalog Compilation — compile()
- L35–L48: Catalog Compilation — valid synthetic content compiles with immutable provenance and no legacy content
- L50–L63: Deterministic Builds and Hashing — independent compiles are byte-identical
- L65–L95: Content Change Tracking — impact report classifies create, update, rename, move, reorder, publish, unpublish, and retire by stable ID

### `tests/content-worker.test.mjs`

- L1–L11: Content Worker and Request Routing — Worker test imports and mock manifest
- L13–L32: Content Worker and Request Routing — environment()
- L34–L41: HTTP Response and Cache Management — active catalog is public JSON and cannot be cached as immutable
- L43–L52: Content Security, CSP and CORS — immutable simulation is sandboxed and frame ancestors are origin allowlisted
- L54–L63: Byte-Range Handling — single byte ranges return 206 and invalid ranges return 416
- L65–L85: Health and Deployment Verification — health reports immutable deployment provenance without exposing configuration
- L87–L97: Content Worker and Request Routing — unknown assets, unsupported methods, HEAD, and missing binding fail safely

### `tests/negative.test.mjs`

- L1–L11: Content Identity and Hierarchy — Negative test imports and fixture setup
- L13–L18: Content Identity and Hierarchy — workspace()
- L20–L20: Content Identity and Hierarchy — file()
- L21–L26: Content Identity and Hierarchy — json()
- L28–L38: Content Identity and Hierarchy — rejects()
- L40–L40: Content Identity and Hierarchy — duplicate sibling slug is rejected
- L41–L41: Content Identity and Hierarchy — duplicate global ID is rejected
- L42–L42: Content Identity and Hierarchy — duplicate sibling order is rejected
- L43–L43: Manifest Schema Contracts — negative order is rejected
- L44–L44: Content Identity and Hierarchy — missing parent is rejected
- L45–L45: Content Identity and Hierarchy — missing shared asset pack is rejected
- L46–L46: Publication Lifecycle and Access Metadata — locked display without entitlement is rejected
- L47–L47: Asset and File Path Validation — path traversal is rejected
- L48–L48: Asset and File Path Validation — case-colliding assets are rejected
- L49–L49: Manifest Schema Contracts — unsupported schema version is rejected
- L50–L50: Asset and File Path Validation — missing declared file is rejected
- L51–L51: Asset and File Path Validation — undeclared file is rejected
- L52–L55: Secret Detection — credential signature is rejected
- L56–L56: Simulation Code Safety — inline malicious script is rejected
- L57–L57: Simulation Code Safety — external script is rejected
- L58–L58: Simulation Code Safety — network API without capability is rejected
- L59–L62: Simulation Code Safety — network API outside the allowlist is rejected
- L63–L63: Simulation Code Safety — malformed CSS is rejected
- L64–L64: Simulation Code Safety — external CSS is rejected
- L65–L70: Simulation Code Safety — unsafe shared SVG is rejected
- L71–L71: Simulation Code Safety — missing HTML accessibility structure is rejected
- L73–L96: Asset and File Path Validation — symbolic-link assets cannot escape a content directory
- L98–L110: Content Identity and Hierarchy — course parent cycle is rejected

### `tests/static-bundle.test.mjs`

- L1–L12: Static Bundle Generation — Static bundle test imports and fixtures
- L14–L16: Static Bundle Generation — temp()
- L18–L27: Static Bundle Generation — build()
- L29–L47: Static Bundle Generation — static bundle publishes the active and immutable catalogs with declared assets
- L49–L67: Publication Lifecycle and Access Metadata — draft simulation assets are excluded while private deployment evidence retains source identity
- L69–L101: Release Retention and Rollback — bundle retains prior immutable releases and can reactivate an exact known-good release
- L103–L130: Content Change Tracking — deployment evidence reports human-readable changes by stable ID
- L132–L153: Deterministic Builds and Hashing — retrying the same source commit with its verified prior bundle is byte-identical
- L155–L177: Deterministic Builds and Hashing — two static bundle builds are byte-identical
- L179–L182: Asset and File Path Validation — bundle builder refuses to replace an arbitrary output directory

### `tests/workflow-policy.test.mjs`

- L1–L11: Pull Request Validation and Automated Merging — Workflow policy test imports and inputs
- L13–L17: Pull Request Validation and Automated Merging — assertPinnedActions()
- L19–L39: Staging Deployment — assertEnvironmentResolvedStagingGate()
- L41–L46: Pull Request Validation and Automated Merging — pull-request validation is read-only, pinned, credential-free, and cannot deploy
- L48–L64: Staging Deployment — staging deployment is trusted-main-only, serialized, disabled by default, and pinned
- L66–L79: Release Retention and Rollback — staging rollback is manual, exact-evidence verified, serialized, and non-production
- L81–L88: Staging Deployment — Wrangler configuration contains no production environment, route, or data binding

## Replay optimization (v4 UI / version 5 replay)

- 495 previous prerequisite pairs retained; 43 new reviewed prerequisites; 22 of the new constraints were violated by the previous order, zero after optimization.
- File transitions reduced from 58 to 38. All 39 files are contiguous and introduced exactly once immediately before their first block. No coordinate IDs or source ranges changed.
- Three previously misleading direct references were removed: the compiler's manifest validator does not load the catalog schema, and two appearance workflow path-filter mentions are not executions. Their learning-order preferences remain in the constraint list.
- All 277 prior replay prefixes (including step 0) map to the smallest new prefix containing all previously built events. Because ordering changed substantially, migration can reveal up to 110 additional prerequisite events. Selected IDs and nested connection-return snapshots are retained where valid. Restart for the new sequence from step zero.

| Phase | Step range | Coordinates |
|---|---:|---:|
| 01 · Repository foundations | 1–8 | 6 |
| 02 · Source and catalog contracts | 9–27 | 13 |
| 03 · Discovery, validation and catalog compiler | 28–70 | 39 |
| 04 · Compiler and negative-case verification | 71–108 | 36 |
| 05 · Immutable bundle and artifact integrity | 109–156 | 39 |
| 06 · Content Worker and local packaging | 157–190 | 29 |
| 07 · Browser appearance verification | 191–217 | 23 |
| 08 · Credential-free PR validation | 218–225 | 7 |
| 09 · Trusted staging deployment and rollback | 226–250 | 23 |
| 10 · Routine publishing and workflow policy | 251–276 | 22 |

### Corrected prior order

| Consumer | Missing prior prerequisite | Evidence |
|---|---|---|
| `scripts/lib/compiler.mjs#L1-L6` | `package.json#L19-L22` | Declared Ajv dependencies before importing them |
| `scripts/lib/compiler.mjs#L1-L6` | `package.json#L1-L6` | Package declares module mode before compiler source |
| `scripts/lib/static-bundle.mjs#L1-L4` | `config/static-assets-policy.json#L1-L7` | Reviewed learning prerequisite: define deployment resource policy before bundle module |
| `scripts/write-impact-summary.mjs#L1-L3` | `scripts/build-static-bundle.mjs#L22-L38` | Reviewed artifact flow: generate deployment evidence before reading it |
| `scripts/lib/verify-static-bundle.mjs#L1-L4` | `scripts/build-static-bundle.mjs#L22-L38` | Reviewed artifact flow: build deployable bundle before verifying it |
| `wrangler.jsonc#L1-L12` | `worker/src/index.js#L5-L9` | Wrangler main entry points to Worker module |
| `scripts/run-wrangler-dry-run.mjs#L1-L4` | `wrangler.jsonc#L17-L47` | Wrangler dry-run consumes development configuration |
| `tests/content-worker.test.mjs#L1-L11` | `worker/src/index.js#L5-L9` | Reviewed learning prerequisite: finish Worker before tests |
| `scripts/verify-deployment.mjs#L1-L3` | `worker/src/index.js#L36-L61` | Health verifier reads the Worker health endpoint |
| `.github/workflows/content-validation.yml#L1-L11` | `scripts/run-wrangler-dry-run.mjs#L6-L14` | Workflow invokes npm run worker:dry-run |
| `.github/workflows/content-staging.yml#L1-L14` | `.github/workflows/content-validation.yml#L33-L42` | Reviewed learning prerequisite: credential-free validation gate before deployment orchestration |
| `.github/workflows/content-staging.yml#L1-L14` | `wrangler.jsonc#L17-L47` | Staging workflow uses configured Wrangler staging environment |
| `.github/workflows/content-staging.yml#L102-L103` | `scripts/run-wrangler-dry-run.mjs#L6-L14` | Workflow invokes npm run worker:dry-run |
| `.github/workflows/content-staging-rollback.yml#L1-L29` | `.github/workflows/content-staging.yml#L123-L129` | Rollback consumes successful staging run and its retained artifact |
| `.github/workflows/content-staging-rollback.yml#L115-L123` | `scripts/run-wrangler-dry-run.mjs#L6-L14` | Rollback workflow packages exact Worker through npm dry-run |
| `scripts/merge-routine-content-pr.mjs#L1-L8` | `.github/workflows/content-validation.yml#L33-L42` | Routine merge checks exact Content validation workflow result |
| `scripts/merge-routine-content-pr.mjs#L1-L8` | `.github/workflows/content-staging.yml#L123-L129` | Routine merge dispatches staging workflow after merge |
| `.github/workflows/routine-content-auto-merge.yml#L1-L15` | `scripts/merge-routine-content-pr.mjs#L80-L96` | Trusted workflow executes merge script |
| `tests/workflow-policy.test.mjs#L1-L11` | `.github/workflows/content-validation.yml#L33-L42` | Policy tests read exact workflow or configuration file .github/workflows/content-validation.yml |
| `tests/workflow-policy.test.mjs#L1-L11` | `.github/workflows/content-staging.yml#L123-L129` | Policy tests read exact workflow or configuration file .github/workflows/content-staging.yml |
| `tests/workflow-policy.test.mjs#L1-L11` | `.github/workflows/content-staging-rollback.yml#L124-L133` | Policy tests read exact workflow or configuration file .github/workflows/content-staging-rollback.yml |
| `tests/workflow-policy.test.mjs#L1-L11` | `wrangler.jsonc#L17-L47` | Policy tests read exact workflow or configuration file wrangler.jsonc |

## Complete learning sequence

| Step | Event | Source |
|---:|---|---|
| 1 | Create file | `.gitignore` |
| 2 | Introduce block | `.gitignore#L1-L6` |
| 3 | Create file | `package.json` |
| 4 | Introduce block | `package.json#L1-L6` |
| 5 | Introduce block | `package.json#L7-L15` |
| 6 | Introduce block | `package.json#L16-L18` |
| 7 | Introduce block | `package.json#L19-L22` |
| 8 | Introduce block | `package.json#L23-L26` |
| 9 | Create file | `schemas/category-v1.schema.json` |
| 10 | Introduce block | `schemas/category-v1.schema.json#L1-L7` |
| 11 | Introduce block | `schemas/category-v1.schema.json#L8-L25` |
| 12 | Create file | `schemas/course-v1.schema.json` |
| 13 | Introduce block | `schemas/course-v1.schema.json#L1-L7` |
| 14 | Introduce block | `schemas/course-v1.schema.json#L8-L37` |
| 15 | Create file | `schemas/section-v1.schema.json` |
| 16 | Introduce block | `schemas/section-v1.schema.json#L1-L7` |
| 17 | Introduce block | `schemas/section-v1.schema.json#L8-L36` |
| 18 | Create file | `schemas/asset-pack-v1.schema.json` |
| 19 | Introduce block | `schemas/asset-pack-v1.schema.json#L1-L7` |
| 20 | Introduce block | `schemas/asset-pack-v1.schema.json#L8-L27` |
| 21 | Create file | `schemas/simulation-v1.schema.json` |
| 22 | Introduce block | `schemas/simulation-v1.schema.json#L1-L7` |
| 23 | Introduce block | `schemas/simulation-v1.schema.json#L8-L63` |
| 24 | Create file | `schemas/catalog-v1.schema.json` |
| 25 | Introduce block | `schemas/catalog-v1.schema.json#L1-L21` |
| 26 | Introduce block | `schemas/catalog-v1.schema.json#L22-L36` |
| 27 | Introduce block | `schemas/catalog-v1.schema.json#L37-L72` |
| 28 | Create file | `scripts/lib/compiler.mjs` |
| 29 | Introduce block | `scripts/lib/compiler.mjs#L1-L6` |
| 30 | Introduce block | `scripts/lib/compiler.mjs#L8-L9` |
| 31 | Introduce block | `scripts/lib/compiler.mjs#L10-L12` |
| 32 | Introduce block | `scripts/lib/compiler.mjs#L13-L20` |
| 33 | Introduce block | `scripts/lib/compiler.mjs#L22-L32` |
| 34 | Introduce block | `scripts/lib/compiler.mjs#L34-L40` |
| 35 | Introduce block | `scripts/lib/compiler.mjs#L42-L44` |
| 36 | Introduce block | `scripts/lib/compiler.mjs#L46-L48` |
| 37 | Introduce block | `scripts/lib/compiler.mjs#L50-L56` |
| 38 | Introduce block | `scripts/lib/compiler.mjs#L58-L67` |
| 39 | Introduce block | `scripts/lib/compiler.mjs#L69-L71` |
| 40 | Introduce block | `scripts/lib/compiler.mjs#L73-L77` |
| 41 | Introduce block | `scripts/lib/compiler.mjs#L79-L83` |
| 42 | Introduce block | `scripts/lib/compiler.mjs#L85-L87` |
| 43 | Introduce block | `scripts/lib/compiler.mjs#L89-L95` |
| 44 | Introduce block | `scripts/lib/compiler.mjs#L97-L105` |
| 45 | Introduce block | `scripts/lib/compiler.mjs#L107-L118` |
| 46 | Introduce block | `scripts/lib/compiler.mjs#L120-L124` |
| 47 | Introduce block | `scripts/lib/compiler.mjs#L126-L154` |
| 48 | Introduce block | `scripts/lib/compiler.mjs#L156-L177` |
| 49 | Introduce block | `scripts/lib/compiler.mjs#L179-L192` |
| 50 | Introduce block | `scripts/lib/compiler.mjs#L194-L198` |
| 51 | Introduce block | `scripts/lib/compiler.mjs#L200-L227` |
| 52 | Introduce block | `scripts/lib/compiler.mjs#L229-L277` |
| 53 | Introduce block | `scripts/lib/compiler.mjs#L279-L351` |
| 54 | Introduce block | `scripts/lib/compiler.mjs#L353-L360` |
| 55 | Introduce block | `scripts/lib/compiler.mjs#L362-L383` |
| 56 | Introduce block | `scripts/lib/compiler.mjs#L385-L428` |
| 57 | Introduce block | `scripts/lib/compiler.mjs#L430-L447` |
| 58 | Create file | `scripts/compile-content.mjs` |
| 59 | Introduce block | `scripts/compile-content.mjs#L1-L5` |
| 60 | Introduce block | `scripts/compile-content.mjs#L7-L8` |
| 61 | Introduce block | `scripts/compile-content.mjs#L9-L12` |
| 62 | Introduce block | `scripts/compile-content.mjs#L14-L19` |
| 63 | Introduce block | `scripts/compile-content.mjs#L21-L22` |
| 64 | Create file | `scripts/scan-repository.mjs` |
| 65 | Introduce block | `scripts/scan-repository.mjs#L1-L3` |
| 66 | Introduce block | `scripts/scan-repository.mjs#L5-L7` |
| 67 | Create file | `scripts/verify-reproducible.mjs` |
| 68 | Introduce block | `scripts/verify-reproducible.mjs#L1-L5` |
| 69 | Introduce block | `scripts/verify-reproducible.mjs#L7-L10` |
| 70 | Introduce block | `scripts/verify-reproducible.mjs#L11-L24` |
| 71 | Create file | `tests/compiler.test.mjs` |
| 72 | Introduce block | `tests/compiler.test.mjs#L1-L11` |
| 73 | Introduce block | `tests/compiler.test.mjs#L13-L18` |
| 74 | Introduce block | `tests/compiler.test.mjs#L20-L23` |
| 75 | Introduce block | `tests/compiler.test.mjs#L25-L29` |
| 76 | Introduce block | `tests/compiler.test.mjs#L31-L33` |
| 77 | Introduce block | `tests/compiler.test.mjs#L35-L48` |
| 78 | Introduce block | `tests/compiler.test.mjs#L50-L63` |
| 79 | Introduce block | `tests/compiler.test.mjs#L65-L95` |
| 80 | Create file | `tests/negative.test.mjs` |
| 81 | Introduce block | `tests/negative.test.mjs#L1-L11` |
| 82 | Introduce block | `tests/negative.test.mjs#L13-L18` |
| 83 | Introduce block | `tests/negative.test.mjs#L20-L20` |
| 84 | Introduce block | `tests/negative.test.mjs#L21-L26` |
| 85 | Introduce block | `tests/negative.test.mjs#L28-L38` |
| 86 | Introduce block | `tests/negative.test.mjs#L40-L40` |
| 87 | Introduce block | `tests/negative.test.mjs#L41-L41` |
| 88 | Introduce block | `tests/negative.test.mjs#L42-L42` |
| 89 | Introduce block | `tests/negative.test.mjs#L43-L43` |
| 90 | Introduce block | `tests/negative.test.mjs#L44-L44` |
| 91 | Introduce block | `tests/negative.test.mjs#L45-L45` |
| 92 | Introduce block | `tests/negative.test.mjs#L46-L46` |
| 93 | Introduce block | `tests/negative.test.mjs#L47-L47` |
| 94 | Introduce block | `tests/negative.test.mjs#L48-L48` |
| 95 | Introduce block | `tests/negative.test.mjs#L49-L49` |
| 96 | Introduce block | `tests/negative.test.mjs#L50-L50` |
| 97 | Introduce block | `tests/negative.test.mjs#L51-L51` |
| 98 | Introduce block | `tests/negative.test.mjs#L52-L55` |
| 99 | Introduce block | `tests/negative.test.mjs#L56-L56` |
| 100 | Introduce block | `tests/negative.test.mjs#L57-L57` |
| 101 | Introduce block | `tests/negative.test.mjs#L58-L58` |
| 102 | Introduce block | `tests/negative.test.mjs#L59-L62` |
| 103 | Introduce block | `tests/negative.test.mjs#L63-L63` |
| 104 | Introduce block | `tests/negative.test.mjs#L64-L64` |
| 105 | Introduce block | `tests/negative.test.mjs#L65-L70` |
| 106 | Introduce block | `tests/negative.test.mjs#L71-L71` |
| 107 | Introduce block | `tests/negative.test.mjs#L73-L96` |
| 108 | Introduce block | `tests/negative.test.mjs#L98-L110` |
| 109 | Create file | `config/static-assets-policy.json` |
| 110 | Introduce block | `config/static-assets-policy.json#L1-L7` |
| 111 | Create file | `scripts/lib/static-bundle.mjs` |
| 112 | Introduce block | `scripts/lib/static-bundle.mjs#L1-L4` |
| 113 | Introduce block | `scripts/lib/static-bundle.mjs#L6-L12` |
| 114 | Introduce block | `scripts/lib/static-bundle.mjs#L14-L16` |
| 115 | Introduce block | `scripts/lib/static-bundle.mjs#L18-L21` |
| 116 | Introduce block | `scripts/lib/static-bundle.mjs#L23-L32` |
| 117 | Introduce block | `scripts/lib/static-bundle.mjs#L34-L41` |
| 118 | Introduce block | `scripts/lib/static-bundle.mjs#L43-L67` |
| 119 | Introduce block | `scripts/lib/static-bundle.mjs#L69-L84` |
| 120 | Introduce block | `scripts/lib/static-bundle.mjs#L86-L105` |
| 121 | Introduce block | `scripts/lib/static-bundle.mjs#L107-L209` |
| 122 | Create file | `scripts/build-static-bundle.mjs` |
| 123 | Introduce block | `scripts/build-static-bundle.mjs#L1-L4` |
| 124 | Introduce block | `scripts/build-static-bundle.mjs#L6-L7` |
| 125 | Introduce block | `scripts/build-static-bundle.mjs#L8-L13` |
| 126 | Introduce block | `scripts/build-static-bundle.mjs#L15-L20` |
| 127 | Introduce block | `scripts/build-static-bundle.mjs#L22-L38` |
| 128 | Create file | `scripts/lib/impact-summary.mjs` |
| 129 | Introduce block | `scripts/lib/impact-summary.mjs#L1-L1` |
| 130 | Introduce block | `scripts/lib/impact-summary.mjs#L3-L35` |
| 131 | Create file | `scripts/write-impact-summary.mjs` |
| 132 | Introduce block | `scripts/write-impact-summary.mjs#L1-L3` |
| 133 | Introduce block | `scripts/write-impact-summary.mjs#L5-L9` |
| 134 | Create file | `scripts/lib/verify-static-bundle.mjs` |
| 135 | Introduce block | `scripts/lib/verify-static-bundle.mjs#L1-L4` |
| 136 | Introduce block | `scripts/lib/verify-static-bundle.mjs#L6-L8` |
| 137 | Introduce block | `scripts/lib/verify-static-bundle.mjs#L10-L27` |
| 138 | Introduce block | `scripts/lib/verify-static-bundle.mjs#L29-L51` |
| 139 | Create file | `scripts/verify-static-bundle.mjs` |
| 140 | Introduce block | `scripts/verify-static-bundle.mjs#L1-L2` |
| 141 | Introduce block | `scripts/verify-static-bundle.mjs#L4-L8` |
| 142 | Introduce block | `scripts/verify-static-bundle.mjs#L10-L16` |
| 143 | Create file | `tests/static-bundle.test.mjs` |
| 144 | Introduce block | `tests/static-bundle.test.mjs#L1-L12` |
| 145 | Introduce block | `tests/static-bundle.test.mjs#L14-L16` |
| 146 | Introduce block | `tests/static-bundle.test.mjs#L18-L27` |
| 147 | Introduce block | `tests/static-bundle.test.mjs#L29-L47` |
| 148 | Introduce block | `tests/static-bundle.test.mjs#L49-L67` |
| 149 | Introduce block | `tests/static-bundle.test.mjs#L69-L101` |
| 150 | Introduce block | `tests/static-bundle.test.mjs#L103-L130` |
| 151 | Introduce block | `tests/static-bundle.test.mjs#L132-L153` |
| 152 | Introduce block | `tests/static-bundle.test.mjs#L155-L177` |
| 153 | Introduce block | `tests/static-bundle.test.mjs#L179-L182` |
| 154 | Create file | `tests/bundle-verification.test.mjs` |
| 155 | Introduce block | `tests/bundle-verification.test.mjs#L1-L12` |
| 156 | Introduce block | `tests/bundle-verification.test.mjs#L14-L37` |
| 157 | Create file | `worker/src/index.js` |
| 158 | Introduce block | `worker/src/index.js#L1-L3` |
| 159 | Introduce block | `worker/src/index.js#L147-L159` |
| 160 | Introduce block | `worker/src/index.js#L126-L145` |
| 161 | Introduce block | `worker/src/index.js#L161-L163` |
| 162 | Introduce block | `worker/src/index.js#L165-L172` |
| 163 | Introduce block | `worker/src/index.js#L181-L186` |
| 164 | Introduce block | `worker/src/index.js#L174-L179` |
| 165 | Introduce block | `worker/src/index.js#L93-L95` |
| 166 | Introduce block | `worker/src/index.js#L63-L91` |
| 167 | Introduce block | `worker/src/index.js#L97-L124` |
| 168 | Introduce block | `worker/src/index.js#L36-L61` |
| 169 | Introduce block | `worker/src/index.js#L11-L34` |
| 170 | Introduce block | `worker/src/index.js#L5-L9` |
| 171 | Create file | `wrangler.jsonc` |
| 172 | Introduce block | `wrangler.jsonc#L1-L12` |
| 173 | Introduce block | `wrangler.jsonc#L13-L16` |
| 174 | Introduce block | `wrangler.jsonc#L17-L47` |
| 175 | Create file | `scripts/run-wrangler-dry-run.mjs` |
| 176 | Introduce block | `scripts/run-wrangler-dry-run.mjs#L1-L4` |
| 177 | Introduce block | `scripts/run-wrangler-dry-run.mjs#L6-L14` |
| 178 | Create file | `tests/content-worker.test.mjs` |
| 179 | Introduce block | `tests/content-worker.test.mjs#L1-L11` |
| 180 | Introduce block | `tests/content-worker.test.mjs#L13-L32` |
| 181 | Introduce block | `tests/content-worker.test.mjs#L34-L41` |
| 182 | Introduce block | `tests/content-worker.test.mjs#L43-L52` |
| 183 | Introduce block | `tests/content-worker.test.mjs#L54-L63` |
| 184 | Introduce block | `tests/content-worker.test.mjs#L65-L85` |
| 185 | Introduce block | `tests/content-worker.test.mjs#L87-L97` |
| 186 | Create file | `scripts/verify-deployment.mjs` |
| 187 | Introduce block | `scripts/verify-deployment.mjs#L1-L3` |
| 188 | Introduce block | `scripts/verify-deployment.mjs#L4-L9` |
| 189 | Introduce block | `scripts/verify-deployment.mjs#L11-L17` |
| 190 | Introduce block | `scripts/verify-deployment.mjs#L19-L44` |
| 191 | Create file | `scripts/select-appearance-scope.mjs` |
| 192 | Introduce block | `scripts/select-appearance-scope.mjs#L1-L3` |
| 193 | Introduce block | `scripts/select-appearance-scope.mjs#L5-L21` |
| 194 | Introduce block | `scripts/select-appearance-scope.mjs#L23-L26` |
| 195 | Introduce block | `scripts/select-appearance-scope.mjs#L28-L34` |
| 196 | Create file | `scripts/verify-appearance.mjs` |
| 197 | Introduce block | `scripts/verify-appearance.mjs#L1-L6` |
| 198 | Introduce block | `scripts/verify-appearance.mjs#L8-L18` |
| 199 | Introduce block | `scripts/verify-appearance.mjs#L19-L21` |
| 200 | Introduce block | `scripts/verify-appearance.mjs#L22-L26` |
| 201 | Introduce block | `scripts/verify-appearance.mjs#L27-L39` |
| 202 | Introduce block | `scripts/verify-appearance.mjs#L40-L43` |
| 203 | Introduce block | `scripts/verify-appearance.mjs#L44-L85` |
| 204 | Introduce block | `scripts/verify-appearance.mjs#L86-L87` |
| 205 | Create file | `tests/appearance-scope.test.mjs` |
| 206 | Introduce block | `tests/appearance-scope.test.mjs#L1-L3` |
| 207 | Introduce block | `tests/appearance-scope.test.mjs#L5-L11` |
| 208 | Introduce block | `tests/appearance-scope.test.mjs#L13-L19` |
| 209 | Introduce block | `tests/appearance-scope.test.mjs#L21-L24` |
| 210 | Create file | `.github/workflows/content-appearance.yml` |
| 211 | Introduce block | `.github/workflows/content-appearance.yml#L1-L20` |
| 212 | Introduce block | `.github/workflows/content-appearance.yml#L22-L30` |
| 213 | Introduce block | `.github/workflows/content-appearance.yml#L31-L49` |
| 214 | Introduce block | `.github/workflows/content-appearance.yml#L50-L55` |
| 215 | Introduce block | `.github/workflows/content-appearance.yml#L56-L60` |
| 216 | Introduce block | `.github/workflows/content-appearance.yml#L61-L65` |
| 217 | Introduce block | `.github/workflows/content-appearance.yml#L66-L73` |
| 218 | Create file | `.github/workflows/content-validation.yml` |
| 219 | Introduce block | `.github/workflows/content-validation.yml#L1-L11` |
| 220 | Introduce block | `.github/workflows/content-validation.yml#L13-L22` |
| 221 | Introduce block | `.github/workflows/content-validation.yml#L23-L26` |
| 222 | Introduce block | `.github/workflows/content-validation.yml#L27-L28` |
| 223 | Introduce block | `.github/workflows/content-validation.yml#L29-L30` |
| 224 | Introduce block | `.github/workflows/content-validation.yml#L31-L32` |
| 225 | Introduce block | `.github/workflows/content-validation.yml#L33-L42` |
| 226 | Create file | `.github/workflows/content-staging.yml` |
| 227 | Introduce block | `.github/workflows/content-staging.yml#L1-L14` |
| 228 | Introduce block | `.github/workflows/content-staging.yml#L16-L35` |
| 229 | Introduce block | `.github/workflows/content-staging.yml#L37-L50` |
| 230 | Introduce block | `.github/workflows/content-staging.yml#L51-L67` |
| 231 | Introduce block | `.github/workflows/content-staging.yml#L68-L71` |
| 232 | Introduce block | `.github/workflows/content-staging.yml#L72-L93` |
| 233 | Introduce block | `.github/workflows/content-staging.yml#L94-L98` |
| 234 | Introduce block | `.github/workflows/content-staging.yml#L99-L101` |
| 235 | Introduce block | `.github/workflows/content-staging.yml#L102-L103` |
| 236 | Introduce block | `.github/workflows/content-staging.yml#L104-L110` |
| 237 | Introduce block | `.github/workflows/content-staging.yml#L111-L115` |
| 238 | Introduce block | `.github/workflows/content-staging.yml#L116-L122` |
| 239 | Introduce block | `.github/workflows/content-staging.yml#L123-L129` |
| 240 | Create file | `.github/workflows/content-staging-rollback.yml` |
| 241 | Introduce block | `.github/workflows/content-staging-rollback.yml#L1-L29` |
| 242 | Introduce block | `.github/workflows/content-staging-rollback.yml#L31-L50` |
| 243 | Introduce block | `.github/workflows/content-staging-rollback.yml#L52-L66` |
| 244 | Introduce block | `.github/workflows/content-staging-rollback.yml#L67-L85` |
| 245 | Introduce block | `.github/workflows/content-staging-rollback.yml#L86-L87` |
| 246 | Introduce block | `.github/workflows/content-staging-rollback.yml#L88-L95` |
| 247 | Introduce block | `.github/workflows/content-staging-rollback.yml#L96-L102` |
| 248 | Introduce block | `.github/workflows/content-staging-rollback.yml#L103-L114` |
| 249 | Introduce block | `.github/workflows/content-staging-rollback.yml#L115-L123` |
| 250 | Introduce block | `.github/workflows/content-staging-rollback.yml#L124-L133` |
| 251 | Create file | `scripts/merge-routine-content-pr.mjs` |
| 252 | Introduce block | `scripts/merge-routine-content-pr.mjs#L1-L8` |
| 253 | Introduce block | `scripts/merge-routine-content-pr.mjs#L10-L13` |
| 254 | Introduce block | `scripts/merge-routine-content-pr.mjs#L15-L27` |
| 255 | Introduce block | `scripts/merge-routine-content-pr.mjs#L29-L45` |
| 256 | Introduce block | `scripts/merge-routine-content-pr.mjs#L47-L50` |
| 257 | Introduce block | `scripts/merge-routine-content-pr.mjs#L52-L60` |
| 258 | Introduce block | `scripts/merge-routine-content-pr.mjs#L62-L66` |
| 259 | Introduce block | `scripts/merge-routine-content-pr.mjs#L67-L70` |
| 260 | Introduce block | `scripts/merge-routine-content-pr.mjs#L72-L79` |
| 261 | Introduce block | `scripts/merge-routine-content-pr.mjs#L80-L96` |
| 262 | Create file | `.github/workflows/routine-content-auto-merge.yml` |
| 263 | Introduce block | `.github/workflows/routine-content-auto-merge.yml#L1-L15` |
| 264 | Introduce block | `.github/workflows/routine-content-auto-merge.yml#L17-L29` |
| 265 | Introduce block | `.github/workflows/routine-content-auto-merge.yml#L30-L33` |
| 266 | Create file | `tests/routine-merge-policy.test.mjs` |
| 267 | Introduce block | `tests/routine-merge-policy.test.mjs#L1-L3` |
| 268 | Introduce block | `tests/routine-merge-policy.test.mjs#L5-L16` |
| 269 | Create file | `tests/workflow-policy.test.mjs` |
| 270 | Introduce block | `tests/workflow-policy.test.mjs#L1-L11` |
| 271 | Introduce block | `tests/workflow-policy.test.mjs#L13-L17` |
| 272 | Introduce block | `tests/workflow-policy.test.mjs#L19-L39` |
| 273 | Introduce block | `tests/workflow-policy.test.mjs#L41-L46` |
| 274 | Introduce block | `tests/workflow-policy.test.mjs#L48-L64` |
| 275 | Introduce block | `tests/workflow-policy.test.mjs#L66-L79` |
| 276 | Introduce block | `tests/workflow-policy.test.mjs#L81-L88` |

## Dependency audit

The complete machine-readable prerequisites and source-supported static reference edges are in `project-data.js`. Explicit local imports, unique same-file call references, schema loading, workflow script references and source-order prerequisites are mapped conservatively. Dynamic calls, external packages and shell internals are not exhaustively resolved. No exceptions among the 538 mapped constraints. These include source-supported references and separately identified learning prerequisites; neither represents an exhaustive compiler-level dependency graph.

## Exclusions

- Documentation: 11
- Educational content: 388
- Educational icon catalog: 1
- Generated dependency lockfile: 1
- Synthetic educational data fixture: 13

Every excluded path and reason is recorded in `project-data.js`. The educational icon catalog is excluded with content; package-lock is generated dependency metadata. Synthetic fixture-dependent tests are indexed but the fixture payloads are intentionally outside this learning view.

## Validation

Data-model checks passed for blob identity, unique source ranges, nonblank source coverage, 22 populated domains, creation-event uniqueness, all mapped prerequisite constraints, and all 277 previous replay prefixes. Browser acceptance and deployment verification are reported separately in the release response; no live browser success is implied by this report.
