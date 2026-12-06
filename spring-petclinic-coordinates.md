# Spring PetClinic — coordinate inventory v0.1

**655 coordinates** at [upstream commit 1a87d2987d2cb7bd4247859db286b068cad1c40c](https://github.com/spring-projects/spring-petclinic/commit/1a87d2987d2cb7bd4247859db286b068cad1c40c) (2026-12-03). Canonical Spring Boot/Thymeleaf implementation, main branch only. This is a proposed finite inventory, not a claim that all possible execution paths have been exhaustively discovered.

## Coordinate rule
Each row is one entity, with unique ID and integer (X,Y,Z): X = domain number; Y = entity type number (ordered below); Z = sequential index within that domain/type. Parent is a containment/traceability link, not necessarily an execution dependency. This initial deterministic categorical layout is not a semantic-distance embedding; preserve IDs and do not renumber existing entities in later revisions. Source files, Java declarations, routes, and conceptual behaviors are distinct entities, even where they share evidence. Tests counted once as test cases, not again as methods. Colors encode domain. All tracked files are represented, including binaries, build and documentation; only Java named types and explicit named methods/constructors are expanded (not implicit/inherited members, anonymous classes or lambdas). File content inspection covered all non-package-info Java files, three schemas, README, application properties and selected templates. Feature/use-case/scenario entries are analyst interpretations, not confirmed runtime observations. No tests executed. Some behavior evidence is grouped by the implementing controller or representative file; exact method-level links can be added later. Excludes external dependencies, generated routes (e.g. actuator), individual statements, configuration keys, resource strings, SQL constraints as standalone points, historical deleted entities and combinations of inputs. Java methods in test helpers are identified by name; this is a manual source inventory, not an AST audit.

## Counts
| Y | Type | Count |
|---:|---|---:|
| 1 | Domain | 9 |
| 2 | Feature | 20 |
| 3 | Use case | 39 |
| 4 | Scenario | 159 |
| 5 | File | 134 |
| 6 | Java type | 50 |
| 7 | Method | 113 |
| 8 | Test case | 83 |
| 9 | HTTP route | 17 |
| 10 | Database table | 7 |
| 11 | Database column | 24 |
| | **Total** | **655** |

| X | Domain | Color | Count |
|---:|---|---|---:|
| 1 | Owner management | #3B82F6 | 114 |
| 2 | Pet management | #22C55E | 119 |
| 3 | Visit management | #A855F7 | 49 |
| 4 | Veterinarian directory | #F59E0B | 52 |
| 5 | Web experience | #06B6D4 | 92 |
| 6 | Persistence and shared models | #64748B | 109 |
| 7 | Application operations | #EF4444 | 60 |
| 8 | Build and delivery | #EC4899 | 28 |
| 9 | Project support | #94A3B8 | 32 |

## All coordinates
| ID | (X,Y,Z) | Type | Entity | Evidence (upstream path at pinned commit) | Parent ID |
|---|---|---|---|---|---|
| PC-01-01-001 | (1,1,1) | Domain | Owner management | README.md / source tree | — |
| PC-01-02-001 | (1,2,1) | Feature | Owner registration | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | — |
| PC-01-02-002 | (1,2,2) | Feature | Owner lookup | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | — |
| PC-01-02-003 | (1,2,3) | Feature | Owner maintenance | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | — |
| PC-01-03-001 | (1,3,1) | Use case | Open owner creation form | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-02-001 |
| PC-01-03-002 | (1,3,2) | Use case | Register owner | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-02-001 |
| PC-01-03-003 | (1,3,3) | Use case | Open owner search form | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-02-002 |
| PC-01-03-004 | (1,3,4) | Use case | Find owners by last-name prefix | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-02-002 |
| PC-01-03-005 | (1,3,5) | Use case | View owner details | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-02-002 |
| PC-01-03-006 | (1,3,6) | Use case | Open owner edit form | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-02-003 |
| PC-01-03-007 | (1,3,7) | Use case | Update owner | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-02-003 |
| PC-01-04-001 | (1,4,1) | Scenario | Blank new owner form | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-001 |
| PC-01-04-002 | (1,4,2) | Scenario | Valid owner saved; redirect to owner details | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-003 | (1,4,3) | Scenario | Invalid fields return form with error | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-004 | (1,4,4) | Scenario | Blank first name | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-005 | (1,4,5) | Scenario | Blank last name | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-006 | (1,4,6) | Scenario | First name exceeds 30 characters | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-007 | (1,4,7) | Scenario | Last name exceeds 30 characters | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-008 | (1,4,8) | Scenario | Blank address | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-009 | (1,4,9) | Scenario | Address exceeds 255 characters | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-010 | (1,4,10) | Scenario | Blank city | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-011 | (1,4,11) | Scenario | City exceeds 80 characters | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-012 | (1,4,12) | Scenario | Blank telephone | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-013 | (1,4,13) | Scenario | Telephone not exactly ten digits | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-002 |
| PC-01-04-014 | (1,4,14) | Scenario | Null last name treated as empty | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-004 |
| PC-01-04-015 | (1,4,15) | Scenario | Whitespace trimmed | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-004 |
| PC-01-04-016 | (1,4,16) | Scenario | Blank/whitespace-only query lists all owners | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-004 |
| PC-01-04-017 | (1,4,17) | Scenario | Zero matches returns not-found error | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-004 |
| PC-01-04-018 | (1,4,18) | Scenario | One match redirects to details | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-004 |
| PC-01-04-019 | (1,4,19) | Scenario | Multiple matches display list | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-004 |
| PC-01-04-020 | (1,4,20) | Scenario | Page below 1 redirects to first page | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-004 |
| PC-01-04-021 | (1,4,21) | Scenario | Page beyond last redirects to first page | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-004 |
| PC-01-04-022 | (1,4,22) | Scenario | Five owners per page; preserve search filter | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-004 |
| PC-01-04-023 | (1,4,23) | Scenario | Existing owner displayed | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-005 |
| PC-01-04-024 | (1,4,24) | Scenario | Missing owner ID raises error | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-005 |
| PC-01-04-025 | (1,4,25) | Scenario | Show owner contact data, pets and visits | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-005 |
| PC-01-04-026 | (1,4,26) | Scenario | Load existing owner | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-006 |
| PC-01-04-027 | (1,4,27) | Scenario | Missing owner raises error | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-006 |
| PC-01-04-028 | (1,4,28) | Scenario | Valid edits persisted | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-007 |
| PC-01-04-029 | (1,4,29) | Scenario | Unchanged owner accepted | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-007 |
| PC-01-04-030 | (1,4,30) | Scenario | Validation failure returns form | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-007 |
| PC-01-04-031 | (1,4,31) | Scenario | ID mismatch redirects to edit with error | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-007 |
| PC-01-04-032 | (1,4,32) | Scenario | Restrict bound fields to contact properties | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-03-007 |
| PC-01-05-001 | (1,5,1) | File | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | — |
| PC-01-05-002 | (1,5,2) | File | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | — |
| PC-01-05-003 | (1,5,3) | File | src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java | src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java | — |
| PC-01-05-004 | (1,5,4) | File | src/main/java/org/springframework/samples/petclinic/owner/package-info.java | src/main/java/org/springframework/samples/petclinic/owner/package-info.java | — |
| PC-01-05-005 | (1,5,5) | File | src/main/resources/templates/owners/createOrUpdateOwnerForm.html | src/main/resources/templates/owners/createOrUpdateOwnerForm.html | — |
| PC-01-05-006 | (1,5,6) | File | src/main/resources/templates/owners/findOwners.html | src/main/resources/templates/owners/findOwners.html | — |
| PC-01-05-007 | (1,5,7) | File | src/main/resources/templates/owners/ownerDetails.html | src/main/resources/templates/owners/ownerDetails.html | — |
| PC-01-05-008 | (1,5,8) | File | src/main/resources/templates/owners/ownersList.html | src/main/resources/templates/owners/ownersList.html | — |
| PC-01-05-009 | (1,5,9) | File | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | — |
| PC-01-05-010 | (1,5,10) | File | src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java | src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java | — |
| PC-01-06-001 | (1,6,1) | Java type | owner.Owner | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-05-001 |
| PC-01-06-002 | (1,6,2) | Java type | owner.OwnerController | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-05-002 |
| PC-01-06-003 | (1,6,3) | Java type | owner.OwnerRepository | src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java | PC-01-05-003 |
| PC-01-06-004 | (1,6,4) | Java type | owner.OwnerControllerTests | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-05-009 |
| PC-01-06-005 | (1,6,5) | Java type | owner.OwnerTests | src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java | PC-01-05-010 |
| PC-01-07-001 | (1,7,1) | Method | Owner#getAddress() | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-002 | (1,7,2) | Method | Owner#setAddress(String) | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-003 | (1,7,3) | Method | Owner#getCity() | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-004 | (1,7,4) | Method | Owner#setCity(String) | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-005 | (1,7,5) | Method | Owner#getTelephone() | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-006 | (1,7,6) | Method | Owner#setTelephone(String) | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-007 | (1,7,7) | Method | Owner#getPets() | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-008 | (1,7,8) | Method | Owner#addPet(Pet) | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-009 | (1,7,9) | Method | Owner#getPet(String) | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-010 | (1,7,10) | Method | Owner#getPet(Integer) | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-011 | (1,7,11) | Method | Owner#getPet(String,boolean) | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-012 | (1,7,12) | Method | Owner#toString() | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-013 | (1,7,13) | Method | Owner#addVisit(Integer,Visit) | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-01-06-001 |
| PC-01-07-014 | (1,7,14) | Method | OwnerController#OwnerController(OwnerRepository) | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-015 | (1,7,15) | Method | OwnerController#setAllowedFields(WebDataBinder) | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-016 | (1,7,16) | Method | OwnerController#findOwner(Integer) | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-017 | (1,7,17) | Method | OwnerController#initCreationForm() | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-018 | (1,7,18) | Method | OwnerController#processCreationForm(Owner,BindingResult,RedirectAttributes) | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-019 | (1,7,19) | Method | OwnerController#initFindForm() | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-020 | (1,7,20) | Method | OwnerController#processFindForm(int,Owner,BindingResult,Model,RedirectAttributes) | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-021 | (1,7,21) | Method | OwnerController#addPaginationModel(int,Model,Page) | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-022 | (1,7,22) | Method | OwnerController#findPaginatedForOwnersLastName(int,String) | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-023 | (1,7,23) | Method | OwnerController#initUpdateOwnerForm() | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-024 | (1,7,24) | Method | OwnerController#processUpdateOwnerForm(Owner,BindingResult,int,RedirectAttributes) | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-025 | (1,7,25) | Method | OwnerController#showOwner(int) | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-06-002 |
| PC-01-07-026 | (1,7,26) | Method | OwnerRepository#findByLastNameStartingWith(String,Pageable) | src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java | PC-01-06-003 |
| PC-01-07-027 | (1,7,27) | Method | OwnerRepository#findById(Integer) | src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java | PC-01-06-003 |
| PC-01-07-028 | (1,7,28) | Method | OwnerControllerTests#george() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-07-029 | (1,7,29) | Method | OwnerControllerTests#setup() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-001 | (1,8,1) | Test case | OwnerControllerTests#initCreationForm() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-002 | (1,8,2) | Test case | OwnerControllerTests#processCreationFormSuccess() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-003 | (1,8,3) | Test case | OwnerControllerTests#processCreationFormHasErrors() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-004 | (1,8,4) | Test case | OwnerControllerTests#processCreationFormRejectsCityLongerThanColumn() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-005 | (1,8,5) | Test case | OwnerControllerTests#processCreationFormRejectsAddressLongerThanColumn() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-006 | (1,8,6) | Test case | OwnerControllerTests#initFindForm() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-007 | (1,8,7) | Test case | OwnerControllerTests#processFindFormSuccess() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-008 | (1,8,8) | Test case | OwnerControllerTests#processFindFormRedirectsOutOfBoundsPageToFirstPage() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-009 | (1,8,9) | Test case | OwnerControllerTests#processFindFormByLastName() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-010 | (1,8,10) | Test case | OwnerControllerTests#processFindFormIgnoresSurroundingWhitespace() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-011 | (1,8,11) | Test case | OwnerControllerTests#processFindFormWithWhitespaceOnlyLastNameReturnsAllOwners() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-012 | (1,8,12) | Test case | OwnerControllerTests#processFindFormNoOwnersFound() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-013 | (1,8,13) | Test case | OwnerControllerTests#initUpdateOwnerForm() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-014 | (1,8,14) | Test case | OwnerControllerTests#processUpdateOwnerFormSuccess() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-015 | (1,8,15) | Test case | OwnerControllerTests#processUpdateOwnerFormUnchangedSuccess() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-016 | (1,8,16) | Test case | OwnerControllerTests#processUpdateOwnerFormHasErrors() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-017 | (1,8,17) | Test case | OwnerControllerTests#showOwner() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-018 | (1,8,18) | Test case | OwnerControllerTests#processUpdateOwnerFormWithIdMismatch() | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | PC-01-06-004 |
| PC-01-08-019 | (1,8,19) | Test case | OwnerTests#addPetAddsPersistedPet() | src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java | PC-01-06-005 |
| PC-01-08-020 | (1,8,20) | Test case | OwnerTests#addPetDoesNotAddDuplicatePet() | src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java | PC-01-06-005 |
| PC-01-09-001 | (1,9,1) | HTTP route | GET /owners/new | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-05-002 |
| PC-01-09-002 | (1,9,2) | HTTP route | POST /owners/new | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-05-002 |
| PC-01-09-003 | (1,9,3) | HTTP route | GET /owners/find | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-05-002 |
| PC-01-09-004 | (1,9,4) | HTTP route | GET /owners | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-05-002 |
| PC-01-09-005 | (1,9,5) | HTTP route | GET /owners/{ownerId}/edit | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-05-002 |
| PC-01-09-006 | (1,9,6) | HTTP route | POST /owners/{ownerId}/edit | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-05-002 |
| PC-01-09-007 | (1,9,7) | HTTP route | GET /owners/{ownerId} | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | PC-01-05-002 |
| PC-02-01-001 | (2,1,1) | Domain | Pet management | README.md / source tree | — |
| PC-02-02-001 | (2,2,1) | Feature | Pet registration | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | — |
| PC-02-02-002 | (2,2,2) | Feature | Pet maintenance | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | — |
| PC-02-02-003 | (2,2,3) | Feature | Pet type catalog | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | — |
| PC-02-03-001 | (2,3,1) | Use case | Open add-pet form | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-02-001 |
| PC-02-03-002 | (2,3,2) | Use case | Register pet | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-02-001 |
| PC-02-03-003 | (2,3,3) | Use case | Open pet edit form | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-02-002 |
| PC-02-03-004 | (2,3,4) | Use case | Update pet | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-02-002 |
| PC-02-03-005 | (2,3,5) | Use case | Load available pet types | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | PC-02-02-003 |
| PC-02-03-006 | (2,3,6) | Use case | Convert type selection | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | PC-02-02-003 |
| PC-02-04-001 | (2,4,1) | Scenario | Associate new pet with existing owner | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-001 |
| PC-02-04-002 | (2,4,2) | Scenario | Missing owner raises error | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-001 |
| PC-02-04-003 | (2,4,3) | Scenario | Populate pet type options | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-001 |
| PC-02-04-004 | (2,4,4) | Scenario | Valid new pet saved | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-002 |
| PC-02-04-005 | (2,4,5) | Scenario | Blank pet name rejected | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-002 |
| PC-02-04-006 | (2,4,6) | Scenario | Name longer than 30 rejected | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-002 |
| PC-02-04-007 | (2,4,7) | Scenario | Missing pet type rejected | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-002 |
| PC-02-04-008 | (2,4,8) | Scenario | Missing birth date rejected | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-002 |
| PC-02-04-009 | (2,4,9) | Scenario | Future birth date rejected | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-002 |
| PC-02-04-010 | (2,4,10) | Scenario | Malformed birth date rejected | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-002 |
| PC-02-04-011 | (2,4,11) | Scenario | Duplicate name under same owner rejected case-insensitively by lookup | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-002 |
| PC-02-04-012 | (2,4,12) | Scenario | Concurrent duplicate rejected by database constraint | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-002 |
| PC-02-04-013 | (2,4,13) | Scenario | Unrelated integrity exception rethrown | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-002 |
| PC-02-04-014 | (2,4,14) | Scenario | Same pet name allowed for different owners | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-002 |
| PC-02-04-015 | (2,4,15) | Scenario | Locate pet under requested owner | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-003 |
| PC-02-04-016 | (2,4,16) | Scenario | Valid edits saved | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-004 |
| PC-02-04-017 | (2,4,17) | Scenario | Unchanged name accepted | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-004 |
| PC-02-04-018 | (2,4,18) | Scenario | Name belonging to another pet of same owner rejected | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-004 |
| PC-02-04-019 | (2,4,19) | Scenario | Future or malformed birth date rejected | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-004 |
| PC-02-04-020 | (2,4,20) | Scenario | Blank name rejected | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-004 |
| PC-02-04-021 | (2,4,21) | Scenario | Other validation errors return form | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-004 |
| PC-02-04-022 | (2,4,22) | Scenario | Duplicate integrity error returns form | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-004 |
| PC-02-04-023 | (2,4,23) | Scenario | Unrelated integrity exception rethrown | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-004 |
| PC-02-04-024 | (2,4,24) | Scenario | Existing pet updated in place | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-004 |
| PC-02-04-025 | (2,4,25) | Scenario | Fallback adds pet if lookup fails | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-004 |
| PC-02-04-026 | (2,4,26) | Scenario | Restrict binding to name, birth date and type | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-03-004 |
| PC-02-04-027 | (2,4,27) | Scenario | Sorted by name | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | PC-02-03-005 |
| PC-02-04-028 | (2,4,28) | Scenario | Print type name | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | PC-02-03-006 |
| PC-02-04-029 | (2,4,29) | Scenario | Null type name prints placeholder | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | PC-02-03-006 |
| PC-02-04-030 | (2,4,30) | Scenario | Parse matching type | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | PC-02-03-006 |
| PC-02-04-031 | (2,4,31) | Scenario | Unknown type throws parse exception | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | PC-02-03-006 |
| PC-02-05-001 | (2,5,1) | File | src/main/java/org/springframework/samples/petclinic/owner/Pet.java | src/main/java/org/springframework/samples/petclinic/owner/Pet.java | — |
| PC-02-05-002 | (2,5,2) | File | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | — |
| PC-02-05-003 | (2,5,3) | File | src/main/java/org/springframework/samples/petclinic/owner/PetType.java | src/main/java/org/springframework/samples/petclinic/owner/PetType.java | — |
| PC-02-05-004 | (2,5,4) | File | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | — |
| PC-02-05-005 | (2,5,5) | File | src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java | src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java | — |
| PC-02-05-006 | (2,5,6) | File | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java | — |
| PC-02-05-007 | (2,5,7) | File | src/main/resources/templates/pets/createOrUpdatePetForm.html | src/main/resources/templates/pets/createOrUpdatePetForm.html | — |
| PC-02-05-008 | (2,5,8) | File | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | — |
| PC-02-05-009 | (2,5,9) | File | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java | — |
| PC-02-05-010 | (2,5,10) | File | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | — |
| PC-02-06-001 | (2,6,1) | Java type | owner.Pet | src/main/java/org/springframework/samples/petclinic/owner/Pet.java | PC-02-05-001 |
| PC-02-06-002 | (2,6,2) | Java type | owner.PetController | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-05-002 |
| PC-02-06-003 | (2,6,3) | Java type | owner.PetType | src/main/java/org/springframework/samples/petclinic/owner/PetType.java | PC-02-05-003 |
| PC-02-06-004 | (2,6,4) | Java type | owner.PetTypeFormatter | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | PC-02-05-004 |
| PC-02-06-005 | (2,6,5) | Java type | owner.PetTypeRepository | src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java | PC-02-05-005 |
| PC-02-06-006 | (2,6,6) | Java type | owner.PetValidator | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java | PC-02-05-006 |
| PC-02-06-007 | (2,6,7) | Java type | owner.PetControllerTests | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-05-008 |
| PC-02-06-008 | (2,6,8) | Java type | PetControllerTests.ProcessCreationFormHasErrors | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-007 |
| PC-02-06-009 | (2,6,9) | Java type | PetControllerTests.ProcessUpdateFormHasErrors | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-007 |
| PC-02-06-010 | (2,6,10) | Java type | owner.PetTypeFormatterTests | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java | PC-02-05-009 |
| PC-02-06-011 | (2,6,11) | Java type | owner.PetValidatorTests | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | PC-02-05-010 |
| PC-02-06-012 | (2,6,12) | Java type | PetValidatorTests.ValidateHasErrors | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | PC-02-06-011 |
| PC-02-07-001 | (2,7,1) | Method | Pet#setBirthDate(LocalDate) | src/main/java/org/springframework/samples/petclinic/owner/Pet.java | PC-02-06-001 |
| PC-02-07-002 | (2,7,2) | Method | Pet#getBirthDate() | src/main/java/org/springframework/samples/petclinic/owner/Pet.java | PC-02-06-001 |
| PC-02-07-003 | (2,7,3) | Method | Pet#getType() | src/main/java/org/springframework/samples/petclinic/owner/Pet.java | PC-02-06-001 |
| PC-02-07-004 | (2,7,4) | Method | Pet#setType(PetType) | src/main/java/org/springframework/samples/petclinic/owner/Pet.java | PC-02-06-001 |
| PC-02-07-005 | (2,7,5) | Method | Pet#getVisits() | src/main/java/org/springframework/samples/petclinic/owner/Pet.java | PC-02-06-001 |
| PC-02-07-006 | (2,7,6) | Method | Pet#addVisit(Visit) | src/main/java/org/springframework/samples/petclinic/owner/Pet.java | PC-02-06-001 |
| PC-02-07-007 | (2,7,7) | Method | PetController#PetController(OwnerRepository,PetTypeRepository) | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-008 | (2,7,8) | Method | PetController#populatePetTypes() | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-009 | (2,7,9) | Method | PetController#findOwner(int) | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-010 | (2,7,10) | Method | PetController#findPet(int,Integer) | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-011 | (2,7,11) | Method | PetController#initOwnerBinder(WebDataBinder) | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-012 | (2,7,12) | Method | PetController#initPetBinder(WebDataBinder) | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-013 | (2,7,13) | Method | PetController#initCreationForm(Owner,ModelMap) | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-014 | (2,7,14) | Method | PetController#processCreationForm(Owner,Pet,BindingResult,RedirectAttributes) | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-015 | (2,7,15) | Method | PetController#initUpdateForm() | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-016 | (2,7,16) | Method | PetController#processUpdateForm(Owner,Pet,BindingResult,RedirectAttributes) | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-017 | (2,7,17) | Method | PetController#updatePetDetails(Owner,Pet) | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-018 | (2,7,18) | Method | PetController#isDuplicatePetNameViolation(DataIntegrityViolationException) | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-06-002 |
| PC-02-07-019 | (2,7,19) | Method | PetTypeFormatter#PetTypeFormatter(PetTypeRepository) | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | PC-02-06-004 |
| PC-02-07-020 | (2,7,20) | Method | PetTypeFormatter#print(PetType,Locale) | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | PC-02-06-004 |
| PC-02-07-021 | (2,7,21) | Method | PetTypeFormatter#parse(String,Locale) | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | PC-02-06-004 |
| PC-02-07-022 | (2,7,22) | Method | PetTypeRepository#findPetTypes() | src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java | PC-02-06-005 |
| PC-02-07-023 | (2,7,23) | Method | PetValidator#validate(Object,Errors) | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java | PC-02-06-006 |
| PC-02-07-024 | (2,7,24) | Method | PetValidator#supports(Class) | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java | PC-02-06-006 |
| PC-02-07-025 | (2,7,25) | Method | PetControllerTests#setup() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-007 |
| PC-02-07-026 | (2,7,26) | Method | PetTypeFormatterTests#setup() | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java | PC-02-06-010 |
| PC-02-07-027 | (2,7,27) | Method | PetTypeFormatterTests#makePetTypes() | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java | PC-02-06-010 |
| PC-02-07-028 | (2,7,28) | Method | PetValidatorTests#setUp() | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | PC-02-06-011 |
| PC-02-08-001 | (2,8,1) | Test case | PetControllerTests#initCreationForm() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-007 |
| PC-02-08-002 | (2,8,2) | Test case | PetControllerTests#processCreationFormSuccess() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-007 |
| PC-02-08-003 | (2,8,3) | Test case | PetControllerTests#initUpdateForm() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-007 |
| PC-02-08-004 | (2,8,4) | Test case | PetControllerTests#processUpdateFormSuccess() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-007 |
| PC-02-08-005 | (2,8,5) | Test case | PetControllerTests#processUpdateFormWithSameName() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-007 |
| PC-02-08-006 | (2,8,6) | Test case | PetControllerTests.ProcessCreationFormHasErrors#processCreationFormWithBlankName() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-008 |
| PC-02-08-007 | (2,8,7) | Test case | PetControllerTests.ProcessCreationFormHasErrors#processCreationFormWithDuplicateName() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-008 |
| PC-02-08-008 | (2,8,8) | Test case | PetControllerTests.ProcessCreationFormHasErrors#processCreationFormWithMissingPetType() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-008 |
| PC-02-08-009 | (2,8,9) | Test case | PetControllerTests.ProcessCreationFormHasErrors#processCreationFormWithInvalidBirthDate() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-008 |
| PC-02-08-010 | (2,8,10) | Test case | PetControllerTests.ProcessCreationFormHasErrors#processCreationFormWithDataIntegrityViolation() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-008 |
| PC-02-08-011 | (2,8,11) | Test case | PetControllerTests.ProcessUpdateFormHasErrors#processUpdateFormWithDuplicateName() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-009 |
| PC-02-08-012 | (2,8,12) | Test case | PetControllerTests.ProcessUpdateFormHasErrors#processUpdateFormWithInvalidBirthDate() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-009 |
| PC-02-08-013 | (2,8,13) | Test case | PetControllerTests.ProcessUpdateFormHasErrors#processUpdateFormWithBlankName() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-009 |
| PC-02-08-014 | (2,8,14) | Test case | PetControllerTests.ProcessUpdateFormHasErrors#processUpdateFormWithDataIntegrityViolation() | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | PC-02-06-009 |
| PC-02-08-015 | (2,8,15) | Test case | PetTypeFormatterTests#testPrint() | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java | PC-02-06-010 |
| PC-02-08-016 | (2,8,16) | Test case | PetTypeFormatterTests#shouldParse() | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java | PC-02-06-010 |
| PC-02-08-017 | (2,8,17) | Test case | PetTypeFormatterTests#shouldThrowParseException() | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java | PC-02-06-010 |
| PC-02-08-018 | (2,8,18) | Test case | PetValidatorTests#supportsPetClass() | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | PC-02-06-011 |
| PC-02-08-019 | (2,8,19) | Test case | PetValidatorTests#doesNotSupportNonPetClass() | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | PC-02-06-011 |
| PC-02-08-020 | (2,8,20) | Test case | PetValidatorTests#validate() | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | PC-02-06-011 |
| PC-02-08-021 | (2,8,21) | Test case | PetValidatorTests.ValidateHasErrors#validateWithInvalidPetName() | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | PC-02-06-012 |
| PC-02-08-022 | (2,8,22) | Test case | PetValidatorTests.ValidateHasErrors#validateWithInvalidPetType() | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | PC-02-06-012 |
| PC-02-08-023 | (2,8,23) | Test case | PetValidatorTests.ValidateHasErrors#validateWithInvalidBirthDate() | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | PC-02-06-012 |
| PC-02-08-024 | (2,8,24) | Test case | PetValidatorTests.ValidateHasErrors#validateWithLongPetName() | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | PC-02-06-012 |
| PC-02-09-001 | (2,9,1) | HTTP route | GET /owners/{ownerId}/pets/new | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-05-002 |
| PC-02-09-002 | (2,9,2) | HTTP route | POST /owners/{ownerId}/pets/new | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-05-002 |
| PC-02-09-003 | (2,9,3) | HTTP route | GET /owners/{ownerId}/pets/{petId}/edit | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-05-002 |
| PC-02-09-004 | (2,9,4) | HTTP route | POST /owners/{ownerId}/pets/{petId}/edit | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | PC-02-05-002 |
| PC-03-01-001 | (3,1,1) | Domain | Visit management | README.md / source tree | — |
| PC-03-02-001 | (3,2,1) | Feature | Visit booking | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | — |
| PC-03-02-002 | (3,2,2) | Feature | Visit history | src/main/resources/templates/owners/ownerDetails.html | — |
| PC-03-03-001 | (3,3,1) | Use case | Open visit form | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-02-001 |
| PC-03-03-002 | (3,3,2) | Use case | Book visit | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-02-001 |
| PC-03-03-003 | (3,3,3) | Use case | View pet visits | src/main/resources/templates/owners/ownerDetails.html | PC-03-02-002 |
| PC-03-04-001 | (3,4,1) | Scenario | Load owner and pet | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-001 |
| PC-03-04-002 | (3,4,2) | Scenario | Missing owner raises error | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-001 |
| PC-03-04-003 | (3,4,3) | Scenario | Missing pet for owner raises error | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-001 |
| PC-03-04-004 | (3,4,4) | Scenario | Default visit date tomorrow | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-001 |
| PC-03-04-005 | (3,4,5) | Scenario | Display pet and owner details | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-001 |
| PC-03-04-006 | (3,4,6) | Scenario | Minimum allowed date tomorrow | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-001 |
| PC-03-04-007 | (3,4,7) | Scenario | Future date and valid description save visit | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-002 |
| PC-03-04-008 | (3,4,8) | Scenario | Today or past date rejected | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-002 |
| PC-03-04-009 | (3,4,9) | Scenario | Invalid date input rejected | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-002 |
| PC-03-04-010 | (3,4,10) | Scenario | Blank description rejected | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-002 |
| PC-03-04-011 | (3,4,11) | Scenario | Description exceeds 255 characters rejected | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-002 |
| PC-03-04-012 | (3,4,12) | Scenario | Form validation errors return form | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-002 |
| PC-03-04-013 | (3,4,13) | Scenario | Bind only date and description | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-002 |
| PC-03-04-014 | (3,4,14) | Scenario | Redirect to owner details with success message | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-03-002 |
| PC-03-04-015 | (3,4,15) | Scenario | Display date and description | src/main/resources/templates/owners/ownerDetails.html | PC-03-03-003 |
| PC-03-04-016 | (3,4,16) | Scenario | Visits ordered by date | src/main/resources/templates/owners/ownerDetails.html | PC-03-03-003 |
| PC-03-04-017 | (3,4,17) | Scenario | Pet with no visits | src/main/resources/templates/owners/ownerDetails.html | PC-03-03-003 |
| PC-03-05-001 | (3,5,1) | File | src/main/java/org/springframework/samples/petclinic/owner/Visit.java | src/main/java/org/springframework/samples/petclinic/owner/Visit.java | — |
| PC-03-05-002 | (3,5,2) | File | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | — |
| PC-03-05-003 | (3,5,3) | File | src/main/resources/templates/pets/createOrUpdateVisitForm.html | src/main/resources/templates/pets/createOrUpdateVisitForm.html | — |
| PC-03-05-004 | (3,5,4) | File | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | — |
| PC-03-06-001 | (3,6,1) | Java type | owner.Visit | src/main/java/org/springframework/samples/petclinic/owner/Visit.java | PC-03-05-001 |
| PC-03-06-002 | (3,6,2) | Java type | owner.VisitController | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-05-002 |
| PC-03-06-003 | (3,6,3) | Java type | owner.VisitControllerTests | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | PC-03-05-004 |
| PC-03-07-001 | (3,7,1) | Method | Visit#Visit() | src/main/java/org/springframework/samples/petclinic/owner/Visit.java | PC-03-06-001 |
| PC-03-07-002 | (3,7,2) | Method | Visit#getDate() | src/main/java/org/springframework/samples/petclinic/owner/Visit.java | PC-03-06-001 |
| PC-03-07-003 | (3,7,3) | Method | Visit#setDate(LocalDate) | src/main/java/org/springframework/samples/petclinic/owner/Visit.java | PC-03-06-001 |
| PC-03-07-004 | (3,7,4) | Method | Visit#getDescription() | src/main/java/org/springframework/samples/petclinic/owner/Visit.java | PC-03-06-001 |
| PC-03-07-005 | (3,7,5) | Method | Visit#setDescription(String) | src/main/java/org/springframework/samples/petclinic/owner/Visit.java | PC-03-06-001 |
| PC-03-07-006 | (3,7,6) | Method | VisitController#VisitController(OwnerRepository) | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-06-002 |
| PC-03-07-007 | (3,7,7) | Method | VisitController#setAllowedFields(WebDataBinder) | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-06-002 |
| PC-03-07-008 | (3,7,8) | Method | VisitController#loadPetWithVisit(int,int,Map) | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-06-002 |
| PC-03-07-009 | (3,7,9) | Method | VisitController#minVisitDate() | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-06-002 |
| PC-03-07-010 | (3,7,10) | Method | VisitController#initNewVisitForm() | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-06-002 |
| PC-03-07-011 | (3,7,11) | Method | VisitController#processNewVisitForm(Owner,int,Visit,BindingResult,RedirectAttributes) | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-06-002 |
| PC-03-07-012 | (3,7,12) | Method | VisitControllerTests#init() | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | PC-03-06-003 |
| PC-03-08-001 | (3,8,1) | Test case | VisitControllerTests#initNewVisitForm() | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | PC-03-06-003 |
| PC-03-08-002 | (3,8,2) | Test case | VisitControllerTests#processNewVisitFormSuccess() | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | PC-03-06-003 |
| PC-03-08-003 | (3,8,3) | Test case | VisitControllerTests#processNewVisitFormHasErrors() | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | PC-03-06-003 |
| PC-03-08-004 | (3,8,4) | Test case | VisitControllerTests#processNewVisitFormHasErrorsWhenVisitDateIsNotInFuture() | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | PC-03-06-003 |
| PC-03-08-005 | (3,8,5) | Test case | VisitControllerTests#processNewVisitFormHasErrorsWhenDescriptionIsTooLong() | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | PC-03-06-003 |
| PC-03-09-001 | (3,9,1) | HTTP route | GET /owners/{ownerId}/pets/{petId}/visits/new | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-05-002 |
| PC-03-09-002 | (3,9,2) | HTTP route | POST /owners/{ownerId}/pets/{petId}/visits/new | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | PC-03-05-002 |
| PC-04-01-001 | (4,1,1) | Domain | Veterinarian directory | README.md / source tree | — |
| PC-04-02-001 | (4,2,1) | Feature | Veterinarian directory | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | — |
| PC-04-02-002 | (4,2,2) | Feature | Veterinarian caching | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | — |
| PC-04-03-001 | (4,3,1) | Use case | Browse veterinarian list | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-02-001 |
| PC-04-03-002 | (4,3,2) | Use case | Retrieve veterinarian resource list | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-02-001 |
| PC-04-03-003 | (4,3,3) | Use case | Cache directory lookups | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | PC-04-02-002 |
| PC-04-04-001 | (4,4,1) | Scenario | Display veterinarian names and specialties | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-03-001 |
| PC-04-04-002 | (4,4,2) | Scenario | Five veterinarians per page | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-03-001 |
| PC-04-04-003 | (4,4,3) | Scenario | Invalid page redirects to page one | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-03-001 |
| PC-04-04-004 | (4,4,4) | Scenario | Specialties sorted by name | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-03-001 |
| PC-04-04-005 | (4,4,5) | Scenario | Veterinarian without specialties | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-03-001 |
| PC-04-04-006 | (4,4,6) | Scenario | Unpaginated response body | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-03-002 |
| PC-04-04-007 | (4,4,7) | Scenario | Serialize vet list and specialties | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-03-002 |
| PC-04-04-008 | (4,4,8) | Scenario | Cache full and paginated queries | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | PC-04-03-003 |
| PC-04-04-009 | (4,4,9) | Scenario | Enable cache statistics | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | PC-04-03-003 |
| PC-04-05-001 | (4,5,1) | File | src/main/java/org/springframework/samples/petclinic/vet/Specialty.java | src/main/java/org/springframework/samples/petclinic/vet/Specialty.java | — |
| PC-04-05-002 | (4,5,2) | File | src/main/java/org/springframework/samples/petclinic/vet/Vet.java | src/main/java/org/springframework/samples/petclinic/vet/Vet.java | — |
| PC-04-05-003 | (4,5,3) | File | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | — |
| PC-04-05-004 | (4,5,4) | File | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | — |
| PC-04-05-005 | (4,5,5) | File | src/main/java/org/springframework/samples/petclinic/vet/Vets.java | src/main/java/org/springframework/samples/petclinic/vet/Vets.java | — |
| PC-04-05-006 | (4,5,6) | File | src/main/java/org/springframework/samples/petclinic/vet/package-info.java | src/main/java/org/springframework/samples/petclinic/vet/package-info.java | — |
| PC-04-05-007 | (4,5,7) | File | src/main/resources/templates/vets/vetList.html | src/main/resources/templates/vets/vetList.html | — |
| PC-04-05-008 | (4,5,8) | File | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | — |
| PC-04-05-009 | (4,5,9) | File | src/test/java/org/springframework/samples/petclinic/vet/VetTests.java | src/test/java/org/springframework/samples/petclinic/vet/VetTests.java | — |
| PC-04-06-001 | (4,6,1) | Java type | vet.Specialty | src/main/java/org/springframework/samples/petclinic/vet/Specialty.java | PC-04-05-001 |
| PC-04-06-002 | (4,6,2) | Java type | vet.Vet | src/main/java/org/springframework/samples/petclinic/vet/Vet.java | PC-04-05-002 |
| PC-04-06-003 | (4,6,3) | Java type | vet.VetController | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-05-003 |
| PC-04-06-004 | (4,6,4) | Java type | vet.VetRepository | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | PC-04-05-004 |
| PC-04-06-005 | (4,6,5) | Java type | vet.Vets | src/main/java/org/springframework/samples/petclinic/vet/Vets.java | PC-04-05-005 |
| PC-04-06-006 | (4,6,6) | Java type | vet.VetControllerTests | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | PC-04-05-008 |
| PC-04-06-007 | (4,6,7) | Java type | vet.VetTests | src/test/java/org/springframework/samples/petclinic/vet/VetTests.java | PC-04-05-009 |
| PC-04-07-001 | (4,7,1) | Method | Vet#getSpecialtiesInternal() | src/main/java/org/springframework/samples/petclinic/vet/Vet.java | PC-04-06-002 |
| PC-04-07-002 | (4,7,2) | Method | Vet#getSpecialties() | src/main/java/org/springframework/samples/petclinic/vet/Vet.java | PC-04-06-002 |
| PC-04-07-003 | (4,7,3) | Method | Vet#getNrOfSpecialties() | src/main/java/org/springframework/samples/petclinic/vet/Vet.java | PC-04-06-002 |
| PC-04-07-004 | (4,7,4) | Method | Vet#addSpecialty(Specialty) | src/main/java/org/springframework/samples/petclinic/vet/Vet.java | PC-04-06-002 |
| PC-04-07-005 | (4,7,5) | Method | VetController#VetController(VetRepository) | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-06-003 |
| PC-04-07-006 | (4,7,6) | Method | VetController#showVetList(int,Model,RedirectAttributes) | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-06-003 |
| PC-04-07-007 | (4,7,7) | Method | VetController#addPaginationModel(int,Page,Model) | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-06-003 |
| PC-04-07-008 | (4,7,8) | Method | VetController#findPaginated(int) | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-06-003 |
| PC-04-07-009 | (4,7,9) | Method | VetController#showResourcesVetList() | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-06-003 |
| PC-04-07-010 | (4,7,10) | Method | VetRepository#findAll() | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | PC-04-06-004 |
| PC-04-07-011 | (4,7,11) | Method | VetRepository#findAll(Pageable) | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | PC-04-06-004 |
| PC-04-07-012 | (4,7,12) | Method | Vets#getVetList() | src/main/java/org/springframework/samples/petclinic/vet/Vets.java | PC-04-06-005 |
| PC-04-07-013 | (4,7,13) | Method | VetControllerTests#james() | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | PC-04-06-006 |
| PC-04-07-014 | (4,7,14) | Method | VetControllerTests#helen() | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | PC-04-06-006 |
| PC-04-07-015 | (4,7,15) | Method | VetControllerTests#setup() | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | PC-04-06-006 |
| PC-04-08-001 | (4,8,1) | Test case | VetControllerTests#showVetListHtml() | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | PC-04-06-006 |
| PC-04-08-002 | (4,8,2) | Test case | VetControllerTests#showVetListRedirectsOutOfBoundsPageToFirstPage() | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | PC-04-06-006 |
| PC-04-08-003 | (4,8,3) | Test case | VetControllerTests#showResourcesVetList() | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | PC-04-06-006 |
| PC-04-08-004 | (4,8,4) | Test case | VetTests#serialization() | src/test/java/org/springframework/samples/petclinic/vet/VetTests.java | PC-04-06-007 |
| PC-04-09-001 | (4,9,1) | HTTP route | GET /vets.html | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-05-003 |
| PC-04-09-002 | (4,9,2) | HTTP route | GET /vets | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | PC-04-05-003 |
| PC-05-01-001 | (5,1,1) | Domain | Web experience | README.md / source tree | — |
| PC-05-02-001 | (5,2,1) | Feature | Home and navigation | src/main/resources/templates/fragments/layout.html | — |
| PC-05-02-002 | (5,2,2) | Feature | Form feedback and presentation | src/main/resources/templates/owners/ownerDetails.html | — |
| PC-05-02-003 | (5,2,3) | Feature | Localization | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | — |
| PC-05-02-004 | (5,2,4) | Feature | Error demonstration | src/main/java/org/springframework/samples/petclinic/system/CrashController.java | — |
| PC-05-03-001 | (5,3,1) | Use case | Open welcome page | src/main/resources/templates/fragments/layout.html | PC-05-02-001 |
| PC-05-03-002 | (5,3,2) | Use case | Navigate between application sections | src/main/resources/templates/fragments/layout.html | PC-05-02-001 |
| PC-05-03-003 | (5,3,3) | Use case | Display field errors and selections | src/main/resources/templates/owners/ownerDetails.html | PC-05-02-002 |
| PC-05-03-004 | (5,3,4) | Use case | Show action feedback | src/main/resources/templates/owners/ownerDetails.html | PC-05-02-002 |
| PC-05-03-005 | (5,3,5) | Use case | Choose locale | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | PC-05-02-003 |
| PC-05-03-006 | (5,3,6) | Use case | Display translated UI | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | PC-05-02-003 |
| PC-05-03-007 | (5,3,7) | Use case | Trigger example failure | src/main/java/org/springframework/samples/petclinic/system/CrashController.java | PC-05-02-004 |
| PC-05-04-001 | (5,4,1) | Scenario | Home | src/main/resources/templates/fragments/layout.html | PC-05-03-002 |
| PC-05-04-002 | (5,4,2) | Scenario | Find owners | src/main/resources/templates/fragments/layout.html | PC-05-03-002 |
| PC-05-04-003 | (5,4,3) | Scenario | Veterinarians | src/main/resources/templates/fragments/layout.html | PC-05-03-002 |
| PC-05-04-004 | (5,4,4) | Scenario | Error demonstration | src/main/resources/templates/fragments/layout.html | PC-05-03-002 |
| PC-05-04-005 | (5,4,5) | Scenario | Responsive menu collapse | src/main/resources/templates/fragments/layout.html | PC-05-03-002 |
| PC-05-04-006 | (5,4,6) | Scenario | Reusable input/select fragments | src/main/resources/templates/owners/ownerDetails.html | PC-05-03-003 |
| PC-05-04-007 | (5,4,7) | Scenario | Show validation feedback | src/main/resources/templates/owners/ownerDetails.html | PC-05-03-003 |
| PC-05-04-008 | (5,4,8) | Scenario | Success message | src/main/resources/templates/owners/ownerDetails.html | PC-05-03-004 |
| PC-05-04-009 | (5,4,9) | Scenario | Error message | src/main/resources/templates/owners/ownerDetails.html | PC-05-03-004 |
| PC-05-04-010 | (5,4,10) | Scenario | Auto-hide alerts after three seconds | src/main/resources/templates/owners/ownerDetails.html | PC-05-03-004 |
| PC-05-04-011 | (5,4,11) | Scenario | Default English | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | PC-05-03-005 |
| PC-05-04-012 | (5,4,12) | Scenario | Session locale change via lang parameter | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | PC-05-03-005 |
| PC-05-04-013 | (5,4,13) | Scenario | Message bundle fallback | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | PC-05-03-006 |
| PC-05-04-014 | (5,4,14) | Scenario | Localized pet and visit forms | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | PC-05-03-006 |
| PC-05-04-015 | (5,4,15) | Scenario | Translation completeness verified | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | PC-05-03-006 |
| PC-05-04-016 | (5,4,16) | Scenario | Hardcoded HTML text checked | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | PC-05-03-006 |
| PC-05-04-017 | (5,4,17) | Scenario | Runtime exception | src/main/java/org/springframework/samples/petclinic/system/CrashController.java | PC-05-03-007 |
| PC-05-04-018 | (5,4,18) | Scenario | HTML error response | src/main/java/org/springframework/samples/petclinic/system/CrashController.java | PC-05-03-007 |
| PC-05-04-019 | (5,4,19) | Scenario | JSON error response | src/main/java/org/springframework/samples/petclinic/system/CrashController.java | PC-05-03-007 |
| PC-05-05-001 | (5,5,1) | File | src/main/java/org/springframework/samples/petclinic/system/CrashController.java | src/main/java/org/springframework/samples/petclinic/system/CrashController.java | — |
| PC-05-05-002 | (5,5,2) | File | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | — |
| PC-05-05-003 | (5,5,3) | File | src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java | src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java | — |
| PC-05-05-004 | (5,5,4) | File | src/main/resources/messages/messages.properties | src/main/resources/messages/messages.properties | — |
| PC-05-05-005 | (5,5,5) | File | src/main/resources/messages/messages_de.properties | src/main/resources/messages/messages_de.properties | — |
| PC-05-05-006 | (5,5,6) | File | src/main/resources/messages/messages_en.properties | src/main/resources/messages/messages_en.properties | — |
| PC-05-05-007 | (5,5,7) | File | src/main/resources/messages/messages_es.properties | src/main/resources/messages/messages_es.properties | — |
| PC-05-05-008 | (5,5,8) | File | src/main/resources/messages/messages_fa.properties | src/main/resources/messages/messages_fa.properties | — |
| PC-05-05-009 | (5,5,9) | File | src/main/resources/messages/messages_hi.properties | src/main/resources/messages/messages_hi.properties | — |
| PC-05-05-010 | (5,5,10) | File | src/main/resources/messages/messages_ja.properties | src/main/resources/messages/messages_ja.properties | — |
| PC-05-05-011 | (5,5,11) | File | src/main/resources/messages/messages_ko.properties | src/main/resources/messages/messages_ko.properties | — |
| PC-05-05-012 | (5,5,12) | File | src/main/resources/messages/messages_pt.properties | src/main/resources/messages/messages_pt.properties | — |
| PC-05-05-013 | (5,5,13) | File | src/main/resources/messages/messages_ru.properties | src/main/resources/messages/messages_ru.properties | — |
| PC-05-05-014 | (5,5,14) | File | src/main/resources/messages/messages_tr.properties | src/main/resources/messages/messages_tr.properties | — |
| PC-05-05-015 | (5,5,15) | File | src/main/resources/static/resources/css/petclinic.css | src/main/resources/static/resources/css/petclinic.css | — |
| PC-05-05-016 | (5,5,16) | File | src/main/resources/static/resources/fonts/montserrat-webfont.eot | src/main/resources/static/resources/fonts/montserrat-webfont.eot | — |
| PC-05-05-017 | (5,5,17) | File | src/main/resources/static/resources/fonts/montserrat-webfont.svg | src/main/resources/static/resources/fonts/montserrat-webfont.svg | — |
| PC-05-05-018 | (5,5,18) | File | src/main/resources/static/resources/fonts/montserrat-webfont.ttf | src/main/resources/static/resources/fonts/montserrat-webfont.ttf | — |
| PC-05-05-019 | (5,5,19) | File | src/main/resources/static/resources/fonts/montserrat-webfont.woff | src/main/resources/static/resources/fonts/montserrat-webfont.woff | — |
| PC-05-05-020 | (5,5,20) | File | src/main/resources/static/resources/fonts/varela_round-webfont.eot | src/main/resources/static/resources/fonts/varela_round-webfont.eot | — |
| PC-05-05-021 | (5,5,21) | File | src/main/resources/static/resources/fonts/varela_round-webfont.svg | src/main/resources/static/resources/fonts/varela_round-webfont.svg | — |
| PC-05-05-022 | (5,5,22) | File | src/main/resources/static/resources/fonts/varela_round-webfont.ttf | src/main/resources/static/resources/fonts/varela_round-webfont.ttf | — |
| PC-05-05-023 | (5,5,23) | File | src/main/resources/static/resources/fonts/varela_round-webfont.woff | src/main/resources/static/resources/fonts/varela_round-webfont.woff | — |
| PC-05-05-024 | (5,5,24) | File | src/main/resources/static/resources/images/favicon.png | src/main/resources/static/resources/images/favicon.png | — |
| PC-05-05-025 | (5,5,25) | File | src/main/resources/static/resources/images/pets.png | src/main/resources/static/resources/images/pets.png | — |
| PC-05-05-026 | (5,5,26) | File | src/main/resources/static/resources/images/spring-logo-dataflow-mobile.png | src/main/resources/static/resources/images/spring-logo-dataflow-mobile.png | — |
| PC-05-05-027 | (5,5,27) | File | src/main/resources/static/resources/images/spring-logo-dataflow.png | src/main/resources/static/resources/images/spring-logo-dataflow.png | — |
| PC-05-05-028 | (5,5,28) | File | src/main/resources/static/resources/images/spring-logo.svg | src/main/resources/static/resources/images/spring-logo.svg | — |
| PC-05-05-029 | (5,5,29) | File | src/main/resources/templates/error.html | src/main/resources/templates/error.html | — |
| PC-05-05-030 | (5,5,30) | File | src/main/resources/templates/fragments/inputField.html | src/main/resources/templates/fragments/inputField.html | — |
| PC-05-05-031 | (5,5,31) | File | src/main/resources/templates/fragments/layout.html | src/main/resources/templates/fragments/layout.html | — |
| PC-05-05-032 | (5,5,32) | File | src/main/resources/templates/fragments/selectField.html | src/main/resources/templates/fragments/selectField.html | — |
| PC-05-05-033 | (5,5,33) | File | src/main/resources/templates/welcome.html | src/main/resources/templates/welcome.html | — |
| PC-05-05-034 | (5,5,34) | File | src/main/scss/header.scss | src/main/scss/header.scss | — |
| PC-05-05-035 | (5,5,35) | File | src/main/scss/petclinic.scss | src/main/scss/petclinic.scss | — |
| PC-05-05-036 | (5,5,36) | File | src/main/scss/responsive.scss | src/main/scss/responsive.scss | — |
| PC-05-05-037 | (5,5,37) | File | src/main/scss/typography.scss | src/main/scss/typography.scss | — |
| PC-05-05-038 | (5,5,38) | File | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java | — |
| PC-05-05-039 | (5,5,39) | File | src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java | src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java | — |
| PC-05-05-040 | (5,5,40) | File | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java | — |
| PC-05-05-041 | (5,5,41) | File | src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java | src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java | — |
| PC-05-06-001 | (5,6,1) | Java type | system.CrashController | src/main/java/org/springframework/samples/petclinic/system/CrashController.java | PC-05-05-001 |
| PC-05-06-002 | (5,6,2) | Java type | system.WebConfiguration | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | PC-05-05-002 |
| PC-05-06-003 | (5,6,3) | Java type | system.WelcomeController | src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java | PC-05-05-003 |
| PC-05-06-004 | (5,6,4) | Java type | system.CrashControllerIntegrationTests | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java | PC-05-05-038 |
| PC-05-06-005 | (5,6,5) | Java type | CrashControllerIntegrationTests.TestConfiguration | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java | PC-05-06-004 |
| PC-05-06-006 | (5,6,6) | Java type | system.CrashControllerTests | src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java | PC-05-05-039 |
| PC-05-06-007 | (5,6,7) | Java type | system.I18nPropertiesSyncTest | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java | PC-05-05-040 |
| PC-05-06-008 | (5,6,8) | Java type | system.WelcomeControllerTests | src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java | PC-05-05-041 |
| PC-05-07-001 | (5,7,1) | Method | CrashController#triggerException() | src/main/java/org/springframework/samples/petclinic/system/CrashController.java | PC-05-06-001 |
| PC-05-07-002 | (5,7,2) | Method | WebConfiguration#localeResolver() | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | PC-05-06-002 |
| PC-05-07-003 | (5,7,3) | Method | WebConfiguration#addInterceptors(InterceptorRegistry) | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | PC-05-06-002 |
| PC-05-07-004 | (5,7,4) | Method | WelcomeController#welcome() | src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java | PC-05-06-003 |
| PC-05-08-001 | (5,8,1) | Test case | CrashControllerIntegrationTests#triggerExceptionJson() | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java | PC-05-06-004 |
| PC-05-08-002 | (5,8,2) | Test case | CrashControllerIntegrationTests#triggerExceptionHtml() | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java | PC-05-06-004 |
| PC-05-08-003 | (5,8,3) | Test case | CrashControllerTests#triggerException() | src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java | PC-05-06-006 |
| PC-05-08-004 | (5,8,4) | Test case | I18nPropertiesSyncTest#checkNonInternationalizedStrings() | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java | PC-05-06-007 |
| PC-05-08-005 | (5,8,5) | Test case | I18nPropertiesSyncTest#checkI18nPropertyFilesAreInSync() | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java | PC-05-06-007 |
| PC-05-08-006 | (5,8,6) | Test case | WelcomeControllerTests#welcome() | src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java | PC-05-06-008 |
| PC-05-09-001 | (5,9,1) | HTTP route | GET / | src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java | PC-05-05-003 |
| PC-05-09-002 | (5,9,2) | HTTP route | GET /oups | src/main/java/org/springframework/samples/petclinic/system/CrashController.java | PC-05-05-001 |
| PC-06-01-001 | (6,1,1) | Domain | Persistence and shared models | README.md / source tree | — |
| PC-06-02-001 | (6,2,1) | Feature | Entity identity and aggregate consistency | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | — |
| PC-06-02-002 | (6,2,2) | Feature | Database persistence | src/main/resources/db/h2/schema.sql | — |
| PC-06-03-001 | (6,3,1) | Use case | Manage entity identity | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-02-001 |
| PC-06-03-002 | (6,3,2) | Use case | Manage owner-pet relationship | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-02-001 |
| PC-06-03-003 | (6,3,3) | Use case | Associate visits | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-02-001 |
| PC-06-03-004 | (6,3,4) | Use case | Initialize database | src/main/resources/db/h2/schema.sql | PC-06-02-002 |
| PC-06-03-005 | (6,3,5) | Use case | Maintain relational integrity | src/main/resources/db/h2/schema.sql | PC-06-02-002 |
| PC-06-04-001 | (6,4,1) | Scenario | New entity has no ID | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-001 |
| PC-06-04-002 | (6,4,2) | Scenario | Persisted entity has generated ID | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-001 |
| PC-06-04-003 | (6,4,3) | Scenario | Ignore null pet | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-002 |
| PC-06-04-004 | (6,4,4) | Scenario | Avoid duplicate object | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-002 |
| PC-06-04-005 | (6,4,5) | Scenario | Avoid duplicate persisted ID | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-002 |
| PC-06-04-006 | (6,4,6) | Scenario | Lookup by ID excludes new pets | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-002 |
| PC-06-04-007 | (6,4,7) | Scenario | Lookup by name ignores case | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-002 |
| PC-06-04-008 | (6,4,8) | Scenario | Optionally ignore new pets | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-002 |
| PC-06-04-009 | (6,4,9) | Scenario | Reject null pet ID | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-003 |
| PC-06-04-010 | (6,4,10) | Scenario | Reject null visit | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-003 |
| PC-06-04-011 | (6,4,11) | Scenario | Reject invalid pet ID | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-003 |
| PC-06-04-012 | (6,4,12) | Scenario | Add visit to matching pet | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | PC-06-03-003 |
| PC-06-04-013 | (6,4,13) | Scenario | Default H2 schema and seed data | src/main/resources/db/h2/schema.sql | PC-06-03-004 |
| PC-06-04-014 | (6,4,14) | Scenario | MySQL profile schema and seed data | src/main/resources/db/h2/schema.sql | PC-06-03-004 |
| PC-06-04-015 | (6,4,15) | Scenario | PostgreSQL profile schema and seed data | src/main/resources/db/h2/schema.sql | PC-06-03-004 |
| PC-06-04-016 | (6,4,16) | Scenario | Owner-pet foreign key | src/main/resources/db/h2/schema.sql | PC-06-03-005 |
| PC-06-04-017 | (6,4,17) | Scenario | Pet-type foreign key | src/main/resources/db/h2/schema.sql | PC-06-03-005 |
| PC-06-04-018 | (6,4,18) | Scenario | Visit-pet foreign key | src/main/resources/db/h2/schema.sql | PC-06-03-005 |
| PC-06-04-019 | (6,4,19) | Scenario | Vet-specialty relationships | src/main/resources/db/h2/schema.sql | PC-06-03-005 |
| PC-06-04-020 | (6,4,20) | Scenario | Owner and pet-name uniqueness | src/main/resources/db/h2/schema.sql | PC-06-03-005 |
| PC-06-04-021 | (6,4,21) | Scenario | PostgreSQL lower-case name index | src/main/resources/db/h2/schema.sql | PC-06-03-005 |
| PC-06-05-001 | (6,5,1) | File | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java | — |
| PC-06-05-002 | (6,5,2) | File | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java | — |
| PC-06-05-003 | (6,5,3) | File | src/main/java/org/springframework/samples/petclinic/model/Person.java | src/main/java/org/springframework/samples/petclinic/model/Person.java | — |
| PC-06-05-004 | (6,5,4) | File | src/main/java/org/springframework/samples/petclinic/model/package-info.java | src/main/java/org/springframework/samples/petclinic/model/package-info.java | — |
| PC-06-05-005 | (6,5,5) | File | src/main/resources/db/h2/data.sql | src/main/resources/db/h2/data.sql | — |
| PC-06-05-006 | (6,5,6) | File | src/main/resources/db/h2/schema.sql | src/main/resources/db/h2/schema.sql | — |
| PC-06-05-007 | (6,5,7) | File | src/main/resources/db/mysql/data.sql | src/main/resources/db/mysql/data.sql | — |
| PC-06-05-008 | (6,5,8) | File | src/main/resources/db/mysql/petclinic_db_setup_mysql.txt | src/main/resources/db/mysql/petclinic_db_setup_mysql.txt | — |
| PC-06-05-009 | (6,5,9) | File | src/main/resources/db/mysql/schema.sql | src/main/resources/db/mysql/schema.sql | — |
| PC-06-05-010 | (6,5,10) | File | src/main/resources/db/mysql/user.sql | src/main/resources/db/mysql/user.sql | — |
| PC-06-05-011 | (6,5,11) | File | src/main/resources/db/postgres/data.sql | src/main/resources/db/postgres/data.sql | — |
| PC-06-05-012 | (6,5,12) | File | src/main/resources/db/postgres/petclinic_db_setup_postgres.txt | src/main/resources/db/postgres/petclinic_db_setup_postgres.txt | — |
| PC-06-05-013 | (6,5,13) | File | src/main/resources/db/postgres/schema.sql | src/main/resources/db/postgres/schema.sql | — |
| PC-06-05-014 | (6,5,14) | File | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java | — |
| PC-06-05-015 | (6,5,15) | File | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | — |
| PC-06-05-016 | (6,5,16) | File | src/test/java/org/springframework/samples/petclinic/service/EntityUtils.java | src/test/java/org/springframework/samples/petclinic/service/EntityUtils.java | — |
| PC-06-06-001 | (6,6,1) | Java type | model.BaseEntity | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java | PC-06-05-001 |
| PC-06-06-002 | (6,6,2) | Java type | model.NamedEntity | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java | PC-06-05-002 |
| PC-06-06-003 | (6,6,3) | Java type | model.Person | src/main/java/org/springframework/samples/petclinic/model/Person.java | PC-06-05-003 |
| PC-06-06-004 | (6,6,4) | Java type | model.ValidatorTests | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java | PC-06-05-014 |
| PC-06-06-005 | (6,6,5) | Java type | service.ClinicServiceTests | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-05-015 |
| PC-06-06-006 | (6,6,6) | Java type | service.EntityUtils | src/test/java/org/springframework/samples/petclinic/service/EntityUtils.java | PC-06-05-016 |
| PC-06-07-001 | (6,7,1) | Method | BaseEntity#getId() | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java | PC-06-06-001 |
| PC-06-07-002 | (6,7,2) | Method | BaseEntity#setId(Integer) | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java | PC-06-06-001 |
| PC-06-07-003 | (6,7,3) | Method | BaseEntity#isNew() | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java | PC-06-06-001 |
| PC-06-07-004 | (6,7,4) | Method | NamedEntity#getName() | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java | PC-06-06-002 |
| PC-06-07-005 | (6,7,5) | Method | NamedEntity#setName(String) | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java | PC-06-06-002 |
| PC-06-07-006 | (6,7,6) | Method | NamedEntity#toString() | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java | PC-06-06-002 |
| PC-06-07-007 | (6,7,7) | Method | Person#getFirstName() | src/main/java/org/springframework/samples/petclinic/model/Person.java | PC-06-06-003 |
| PC-06-07-008 | (6,7,8) | Method | Person#setFirstName(String) | src/main/java/org/springframework/samples/petclinic/model/Person.java | PC-06-06-003 |
| PC-06-07-009 | (6,7,9) | Method | Person#getLastName() | src/main/java/org/springframework/samples/petclinic/model/Person.java | PC-06-06-003 |
| PC-06-07-010 | (6,7,10) | Method | Person#setLastName(String) | src/main/java/org/springframework/samples/petclinic/model/Person.java | PC-06-06-003 |
| PC-06-07-011 | (6,7,11) | Method | ValidatorTests#createValidator() | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java | PC-06-06-004 |
| PC-06-07-012 | (6,7,12) | Method | ValidatorTests#getOnlyViolation() | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java | PC-06-06-004 |
| PC-06-07-013 | (6,7,13) | Method | EntityUtils#getById() | src/test/java/org/springframework/samples/petclinic/service/EntityUtils.java | PC-06-06-006 |
| PC-06-08-001 | (6,8,1) | Test case | ValidatorTests#shouldNotValidateWhenFirstNameEmpty() | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java | PC-06-06-004 |
| PC-06-08-002 | (6,8,2) | Test case | ValidatorTests#shouldNotValidateWhenLastNameEmpty() | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java | PC-06-06-004 |
| PC-06-08-003 | (6,8,3) | Test case | ClinicServiceTests#shouldFindOwnersByLastName() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-08-004 | (6,8,4) | Test case | ClinicServiceTests#shouldFindSingleOwnerWithPet() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-08-005 | (6,8,5) | Test case | ClinicServiceTests#shouldInsertOwner() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-08-006 | (6,8,6) | Test case | ClinicServiceTests#shouldUpdateOwner() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-08-007 | (6,8,7) | Test case | ClinicServiceTests#shouldFindAllPetTypes() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-08-008 | (6,8,8) | Test case | ClinicServiceTests#shouldInsertPetIntoDatabaseAndGenerateId() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-08-009 | (6,8,9) | Test case | ClinicServiceTests#shouldUpdatePetName() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-08-010 | (6,8,10) | Test case | ClinicServiceTests#shouldFindVets() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-08-011 | (6,8,11) | Test case | ClinicServiceTests#shouldAddNewVisitForPet() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-08-012 | (6,8,12) | Test case | ClinicServiceTests#shouldFindVisitsByPetId() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-08-013 | (6,8,13) | Test case | ClinicServiceTests#shouldFailToInsertDuplicatePetNameForSameOwner() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-08-014 | (6,8,14) | Test case | ClinicServiceTests#shouldAllowSamePetNameForDifferentOwners() | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | PC-06-06-005 |
| PC-06-10-001 | (6,10,1) | Database table | vets | src/main/resources/db/h2/schema.sql | PC-06-05-006 |
| PC-06-10-002 | (6,10,2) | Database table | specialties | src/main/resources/db/h2/schema.sql | PC-06-05-006 |
| PC-06-10-003 | (6,10,3) | Database table | vet_specialties | src/main/resources/db/h2/schema.sql | PC-06-05-006 |
| PC-06-10-004 | (6,10,4) | Database table | types | src/main/resources/db/h2/schema.sql | PC-06-05-006 |
| PC-06-10-005 | (6,10,5) | Database table | owners | src/main/resources/db/h2/schema.sql | PC-06-05-006 |
| PC-06-10-006 | (6,10,6) | Database table | pets | src/main/resources/db/h2/schema.sql | PC-06-05-006 |
| PC-06-10-007 | (6,10,7) | Database table | visits | src/main/resources/db/h2/schema.sql | PC-06-05-006 |
| PC-06-11-001 | (6,11,1) | Database column | vets.id | src/main/resources/db/h2/schema.sql | PC-06-10-001 |
| PC-06-11-002 | (6,11,2) | Database column | vets.first_name | src/main/resources/db/h2/schema.sql | PC-06-10-001 |
| PC-06-11-003 | (6,11,3) | Database column | vets.last_name | src/main/resources/db/h2/schema.sql | PC-06-10-001 |
| PC-06-11-004 | (6,11,4) | Database column | specialties.id | src/main/resources/db/h2/schema.sql | PC-06-10-002 |
| PC-06-11-005 | (6,11,5) | Database column | specialties.name | src/main/resources/db/h2/schema.sql | PC-06-10-002 |
| PC-06-11-006 | (6,11,6) | Database column | vet_specialties.vet_id | src/main/resources/db/h2/schema.sql | PC-06-10-003 |
| PC-06-11-007 | (6,11,7) | Database column | vet_specialties.specialty_id | src/main/resources/db/h2/schema.sql | PC-06-10-003 |
| PC-06-11-008 | (6,11,8) | Database column | types.id | src/main/resources/db/h2/schema.sql | PC-06-10-004 |
| PC-06-11-009 | (6,11,9) | Database column | types.name | src/main/resources/db/h2/schema.sql | PC-06-10-004 |
| PC-06-11-010 | (6,11,10) | Database column | owners.id | src/main/resources/db/h2/schema.sql | PC-06-10-005 |
| PC-06-11-011 | (6,11,11) | Database column | owners.first_name | src/main/resources/db/h2/schema.sql | PC-06-10-005 |
| PC-06-11-012 | (6,11,12) | Database column | owners.last_name | src/main/resources/db/h2/schema.sql | PC-06-10-005 |
| PC-06-11-013 | (6,11,13) | Database column | owners.address | src/main/resources/db/h2/schema.sql | PC-06-10-005 |
| PC-06-11-014 | (6,11,14) | Database column | owners.city | src/main/resources/db/h2/schema.sql | PC-06-10-005 |
| PC-06-11-015 | (6,11,15) | Database column | owners.telephone | src/main/resources/db/h2/schema.sql | PC-06-10-005 |
| PC-06-11-016 | (6,11,16) | Database column | pets.id | src/main/resources/db/h2/schema.sql | PC-06-10-006 |
| PC-06-11-017 | (6,11,17) | Database column | pets.name | src/main/resources/db/h2/schema.sql | PC-06-10-006 |
| PC-06-11-018 | (6,11,18) | Database column | pets.birth_date | src/main/resources/db/h2/schema.sql | PC-06-10-006 |
| PC-06-11-019 | (6,11,19) | Database column | pets.type_id | src/main/resources/db/h2/schema.sql | PC-06-10-006 |
| PC-06-11-020 | (6,11,20) | Database column | pets.owner_id | src/main/resources/db/h2/schema.sql | PC-06-10-006 |
| PC-06-11-021 | (6,11,21) | Database column | visits.id | src/main/resources/db/h2/schema.sql | PC-06-10-007 |
| PC-06-11-022 | (6,11,22) | Database column | visits.pet_id | src/main/resources/db/h2/schema.sql | PC-06-10-007 |
| PC-06-11-023 | (6,11,23) | Database column | visits.visit_date | src/main/resources/db/h2/schema.sql | PC-06-10-007 |
| PC-06-11-024 | (6,11,24) | Database column | visits.description | src/main/resources/db/h2/schema.sql | PC-06-10-007 |
| PC-07-01-001 | (7,1,1) | Domain | Application operations | README.md / source tree | — |
| PC-07-02-001 | (7,2,1) | Feature | Application bootstrap | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | — |
| PC-07-02-002 | (7,2,2) | Feature | Database environment support | README.md | — |
| PC-07-03-001 | (7,3,1) | Use case | Run application | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | PC-07-02-001 |
| PC-07-03-002 | (7,3,2) | Use case | Monitor application | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | PC-07-02-001 |
| PC-07-03-003 | (7,3,3) | Use case | Run database locally | README.md | PC-07-02-002 |
| PC-07-03-004 | (7,3,4) | Use case | Run development/test application | README.md | PC-07-02-002 |
| PC-07-04-001 | (7,4,1) | Scenario | Start Spring Boot | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | PC-07-03-001 |
| PC-07-04-002 | (7,4,2) | Scenario | Register native runtime resource and reflection hints | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | PC-07-03-001 |
| PC-07-04-003 | (7,4,3) | Scenario | Actuator endpoints exposed in sample configuration | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | PC-07-03-002 |
| PC-07-04-004 | (7,4,4) | Scenario | Logging configured | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | PC-07-03-002 |
| PC-07-04-005 | (7,4,5) | Scenario | H2 console documented for local use | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | PC-07-03-002 |
| PC-07-04-006 | (7,4,6) | Scenario | H2 in memory | README.md | PC-07-03-003 |
| PC-07-04-007 | (7,4,7) | Scenario | MySQL persistent profile | README.md | PC-07-03-003 |
| PC-07-04-008 | (7,4,8) | Scenario | PostgreSQL persistent profile | README.md | PC-07-03-003 |
| PC-07-04-009 | (7,4,9) | Scenario | Docker Compose database services | README.md | PC-07-03-003 |
| PC-07-04-010 | (7,4,10) | Scenario | Default development application | README.md | PC-07-03-004 |
| PC-07-04-011 | (7,4,11) | Scenario | MySQL Testcontainers | README.md | PC-07-03-004 |
| PC-07-04-012 | (7,4,12) | Scenario | PostgreSQL Docker Compose | README.md | PC-07-03-004 |
| PC-07-05-001 | (7,5,1) | File | docker-compose.yml | docker-compose.yml | — |
| PC-07-05-002 | (7,5,2) | File | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | — |
| PC-07-05-003 | (7,5,3) | File | src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java | src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java | — |
| PC-07-05-004 | (7,5,4) | File | src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java | src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java | — |
| PC-07-05-005 | (7,5,5) | File | src/main/resources/application-mysql.properties | src/main/resources/application-mysql.properties | — |
| PC-07-05-006 | (7,5,6) | File | src/main/resources/application-postgres.properties | src/main/resources/application-postgres.properties | — |
| PC-07-05-007 | (7,5,7) | File | src/main/resources/application.properties | src/main/resources/application.properties | — |
| PC-07-05-008 | (7,5,8) | File | src/main/resources/banner.txt | src/main/resources/banner.txt | — |
| PC-07-05-009 | (7,5,9) | File | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java | — |
| PC-07-05-010 | (7,5,10) | File | src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java | src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java | — |
| PC-07-05-011 | (7,5,11) | File | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | — |
| PC-07-05-012 | (7,5,12) | File | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | — |
| PC-07-06-001 | (7,6,1) | Java type | PetClinicApplication | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | PC-07-05-002 |
| PC-07-06-002 | (7,6,2) | Java type | PetClinicRuntimeHints | src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java | PC-07-05-003 |
| PC-07-06-003 | (7,6,3) | Java type | system.CacheConfiguration | src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java | PC-07-05-004 |
| PC-07-06-004 | (7,6,4) | Java type | MySqlIntegrationTests | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java | PC-07-05-009 |
| PC-07-06-005 | (7,6,5) | Java type | MysqlTestApplication | src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java | PC-07-05-010 |
| PC-07-06-006 | (7,6,6) | Java type | PetClinicIntegrationTests | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | PC-07-05-011 |
| PC-07-06-007 | (7,6,7) | Java type | PostgresIntegrationTests | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | PC-07-05-012 |
| PC-07-06-008 | (7,6,8) | Java type | PostgresIntegrationTests.PropertiesLogger | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | PC-07-06-007 |
| PC-07-07-001 | (7,7,1) | Method | PetClinicApplication#main(String[]) | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | PC-07-06-001 |
| PC-07-07-002 | (7,7,2) | Method | PetClinicRuntimeHints#registerHints(RuntimeHints,ClassLoader) | src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java | PC-07-06-002 |
| PC-07-07-003 | (7,7,3) | Method | CacheConfiguration#petclinicCacheConfigurationCustomizer() | src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java | PC-07-06-003 |
| PC-07-07-004 | (7,7,4) | Method | CacheConfiguration#cacheConfiguration() | src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java | PC-07-06-003 |
| PC-07-07-005 | (7,7,5) | Method | MysqlTestApplication#container() | src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java | PC-07-06-005 |
| PC-07-07-006 | (7,7,6) | Method | MysqlTestApplication#main() | src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java | PC-07-06-005 |
| PC-07-07-007 | (7,7,7) | Method | PetClinicIntegrationTests#main() | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | PC-07-06-006 |
| PC-07-07-008 | (7,7,8) | Method | PostgresIntegrationTests#available() | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | PC-07-06-007 |
| PC-07-07-009 | (7,7,9) | Method | PostgresIntegrationTests#main() | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | PC-07-06-007 |
| PC-07-07-010 | (7,7,10) | Method | PostgresIntegrationTests.PropertiesLogger#onApplicationEvent() | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | PC-07-06-008 |
| PC-07-07-011 | (7,7,11) | Method | PostgresIntegrationTests.PropertiesLogger#printProperties() | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | PC-07-06-008 |
| PC-07-07-012 | (7,7,12) | Method | PostgresIntegrationTests.PropertiesLogger#findPropertiesPropertySources() | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | PC-07-06-008 |
| PC-07-08-001 | (7,8,1) | Test case | MySqlIntegrationTests#findAll() | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java | PC-07-06-004 |
| PC-07-08-002 | (7,8,2) | Test case | MySqlIntegrationTests#ownerDetails() | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java | PC-07-06-004 |
| PC-07-08-003 | (7,8,3) | Test case | PetClinicIntegrationTests#findAll() | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | PC-07-06-006 |
| PC-07-08-004 | (7,8,4) | Test case | PetClinicIntegrationTests#ownerDetails() | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | PC-07-06-006 |
| PC-07-08-005 | (7,8,5) | Test case | PetClinicIntegrationTests#ownerList() | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | PC-07-06-006 |
| PC-07-08-006 | (7,8,6) | Test case | PetClinicIntegrationTests#petFormLocalization() | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | PC-07-06-006 |
| PC-07-08-007 | (7,8,7) | Test case | PetClinicIntegrationTests#visitFormLocalization() | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | PC-07-06-006 |
| PC-07-08-008 | (7,8,8) | Test case | PostgresIntegrationTests#findAll() | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | PC-07-06-007 |
| PC-07-08-009 | (7,8,9) | Test case | PostgresIntegrationTests#ownerDetails() | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | PC-07-06-007 |
| PC-08-01-001 | (8,1,1) | Domain | Build and delivery | README.md / source tree | — |
| PC-08-02-001 | (8,2,1) | Feature | Build and packaging | pom.xml | — |
| PC-08-03-001 | (8,3,1) | Use case | Build application | pom.xml | PC-08-02-001 |
| PC-08-03-002 | (8,3,2) | Use case | Package and deploy | pom.xml | PC-08-02-001 |
| PC-08-04-001 | (8,4,1) | Scenario | Maven wrapper build | pom.xml | PC-08-03-001 |
| PC-08-04-002 | (8,4,2) | Scenario | Gradle wrapper build | pom.xml | PC-08-03-001 |
| PC-08-04-003 | (8,4,3) | Scenario | Generate CSS with Maven css profile | pom.xml | PC-08-03-001 |
| PC-08-04-004 | (8,4,4) | Scenario | Build OCI container with Spring Boot build plugin | pom.xml | PC-08-03-002 |
| PC-08-04-005 | (8,4,5) | Scenario | Run container image | pom.xml | PC-08-03-002 |
| PC-08-04-006 | (8,4,6) | Scenario | Kubernetes manifests | pom.xml | PC-08-03-002 |
| PC-08-04-007 | (8,4,7) | Scenario | CI Maven and Gradle workflows | pom.xml | PC-08-03-002 |
| PC-08-04-008 | (8,4,8) | Scenario | Cluster deployment and test workflow | pom.xml | PC-08-03-002 |
| PC-08-05-001 | (8,5,1) | File | .github/workflows/deploy-and-test-cluster.yml | .github/workflows/deploy-and-test-cluster.yml | — |
| PC-08-05-002 | (8,5,2) | File | .github/workflows/gradle-build.yml | .github/workflows/gradle-build.yml | — |
| PC-08-05-003 | (8,5,3) | File | .github/workflows/maven-build.yml | .github/workflows/maven-build.yml | — |
| PC-08-05-004 | (8,5,4) | File | .mvn/wrapper/maven-wrapper.properties | .mvn/wrapper/maven-wrapper.properties | — |
| PC-08-05-005 | (8,5,5) | File | build.gradle | build.gradle | — |
| PC-08-05-006 | (8,5,6) | File | gradle.properties | gradle.properties | — |
| PC-08-05-007 | (8,5,7) | File | gradle/wrapper/gradle-wrapper.jar | gradle/wrapper/gradle-wrapper.jar | — |
| PC-08-05-008 | (8,5,8) | File | gradle/wrapper/gradle-wrapper.properties | gradle/wrapper/gradle-wrapper.properties | — |
| PC-08-05-009 | (8,5,9) | File | gradlew | gradlew | — |
| PC-08-05-010 | (8,5,10) | File | gradlew.bat | gradlew.bat | — |
| PC-08-05-011 | (8,5,11) | File | k8s/db.yml | k8s/db.yml | — |
| PC-08-05-012 | (8,5,12) | File | k8s/petclinic.yml | k8s/petclinic.yml | — |
| PC-08-05-013 | (8,5,13) | File | mvnw | mvnw | — |
| PC-08-05-014 | (8,5,14) | File | mvnw.cmd | mvnw.cmd | — |
| PC-08-05-015 | (8,5,15) | File | pom.xml | pom.xml | — |
| PC-08-05-016 | (8,5,16) | File | settings.gradle | settings.gradle | — |
| PC-09-01-001 | (9,1,1) | Domain | Project support | README.md / source tree | — |
| PC-09-02-001 | (9,2,1) | Feature | Development and quality support | README.md | — |
| PC-09-03-001 | (9,3,1) | Use case | Set up development environment | README.md | PC-09-02-001 |
| PC-09-03-002 | (9,3,2) | Use case | Verify application | README.md | PC-09-02-001 |
| PC-09-04-001 | (9,4,1) | Scenario | IDE setup | README.md | PC-09-03-001 |
| PC-09-04-002 | (9,4,2) | Scenario | Devcontainer | README.md | PC-09-03-001 |
| PC-09-04-003 | (9,4,3) | Scenario | Gitpod/Codespaces | README.md | PC-09-03-001 |
| PC-09-04-004 | (9,4,4) | Scenario | Unit tests | README.md | PC-09-03-002 |
| PC-09-04-005 | (9,4,5) | Scenario | MVC tests | README.md | PC-09-03-002 |
| PC-09-04-006 | (9,4,6) | Scenario | Database integration tests | README.md | PC-09-03-002 |
| PC-09-04-007 | (9,4,7) | Scenario | Concurrent duplicate-name test | README.md | PC-09-03-002 |
| PC-09-04-008 | (9,4,8) | Scenario | Localization tests | README.md | PC-09-03-002 |
| PC-09-04-009 | (9,4,9) | Scenario | JMeter test plan | README.md | PC-09-03-002 |
| PC-09-04-010 | (9,4,10) | Scenario | Checkstyle configuration | README.md | PC-09-03-002 |
| PC-09-05-001 | (9,5,1) | File | .devcontainer/Dockerfile | .devcontainer/Dockerfile | — |
| PC-09-05-002 | (9,5,2) | File | .devcontainer/devcontainer-lock.json | .devcontainer/devcontainer-lock.json | — |
| PC-09-05-003 | (9,5,3) | File | .devcontainer/devcontainer.json | .devcontainer/devcontainer.json | — |
| PC-09-05-004 | (9,5,4) | File | .editorconfig | .editorconfig | — |
| PC-09-05-005 | (9,5,5) | File | .gitattributes | .gitattributes | — |
| PC-09-05-006 | (9,5,6) | File | .github/dco.yml | .github/dco.yml | — |
| PC-09-05-007 | (9,5,7) | File | .gitignore | .gitignore | — |
| PC-09-05-008 | (9,5,8) | File | .gitpod.yml | .gitpod.yml | — |
| PC-09-05-009 | (9,5,9) | File | LICENSE.txt | LICENSE.txt | — |
| PC-09-05-010 | (9,5,10) | File | README.md | README.md | — |
| PC-09-05-011 | (9,5,11) | File | src/checkstyle/nohttp-checkstyle-suppressions.xml | src/checkstyle/nohttp-checkstyle-suppressions.xml | — |
| PC-09-05-012 | (9,5,12) | File | src/checkstyle/nohttp-checkstyle.xml | src/checkstyle/nohttp-checkstyle.xml | — |
| PC-09-05-013 | (9,5,13) | File | src/main/java/org/springframework/samples/petclinic/package-info.java | src/main/java/org/springframework/samples/petclinic/package-info.java | — |
| PC-09-05-014 | (9,5,14) | File | src/main/java/org/springframework/samples/petclinic/system/package-info.java | src/main/java/org/springframework/samples/petclinic/system/package-info.java | — |
| PC-09-05-015 | (9,5,15) | File | src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java | src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java | — |
| PC-09-05-016 | (9,5,16) | File | src/test/jmeter/petclinic_test_plan.jmx | src/test/jmeter/petclinic_test_plan.jmx | — |
| PC-09-06-001 | (9,6,1) | Java type | PetClinicConcurrencyTests | src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java | PC-09-05-015 |
| PC-09-08-001 | (9,8,1) | Test case | PetClinicConcurrencyTests#testDuplicatePetNameRaceConditionIsBlocked() | src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java | PC-09-06-001 |

## Commit history review
Reviewed 100 recent upstream commit messages (not every historical diff). History is evidence/context, not additional current-state coordinates. Current snapshot is pinned above; retired features require a separate historical inventory. The complete recursive tracked-file tree returned truncated=false; 134 blob paths counted, 134 mapped. Source tree: https://github.com/spring-projects/spring-petclinic/tree/1a87d2987d2cb7bd4247859db286b068cad1c40c.

| Date | Commit | Message |
|---|---|---|
| 2026-12-03 | [1a87d298](https://github.com/spring-projects/spring-petclinic/commit/1a87d2987d2cb7bd4247859db286b068cad1c40c) | Fix some compiler warnings |
| 2026-12-02 | [89f56936](https://github.com/spring-projects/spring-petclinic/commit/89f56936c2e0449de24d7656a6072c04277314de) | Fix tests from older pull request |
| 2026-12-02 | [71ee189d](https://github.com/spring-projects/spring-petclinic/commit/71ee189d6097f5253fd2e2ac7869bbfd08b2d4ba) | Classify repository as Java instead of CSS on GitHub |
| 2026-12-02 | [8b9d463a](https://github.com/spring-projects/spring-petclinic/commit/8b9d463aa6874008a2d76b5ae90452e217996537) | i18n: use localized message expressions in pet and visit forms |
| 2026-11-28 | [6b2ad3e4](https://github.com/spring-projects/spring-petclinic/commit/6b2ad3e46f086bcafdb102314a605e837f582e1e) | Upgrade Java 17 build, native, and container dependencies |
| 2026-11-26 | [3aae6ccd](https://github.com/spring-projects/spring-petclinic/commit/3aae6ccdd35535054dc972439a461243d41655e2) | [GR-82206] Fix Gradle native test task configuration |
| 2026-11-26 | [1fc12f57](https://github.com/spring-projects/spring-petclinic/commit/1fc12f5745dc675736cfae640370fc37fca02f8d) | Upgrade to Spring Boot 4.2.0 |
| 2026-09-29 | [500158f7](https://github.com/spring-projects/spring-petclinic/commit/500158f732419217507c7656904b8e6aa1bcc0d6) | added redirection to the page when the user types a page that is out of bounds |
| 2026-09-29 | [0d064b04](https://github.com/spring-projects/spring-petclinic/commit/0d064b04958da7715a9138459bafbde3bd10949d) | adding integer overflow mitigations from user controlled input |
| 2026-09-29 | [b33136f5](https://github.com/spring-projects/spring-petclinic/commit/b33136f5e6151b4da44c5cba452955b79449dcb8) | adding integer overflow mitigations from user controlled input |
| 2026-09-29 | [f3c74834](https://github.com/spring-projects/spring-petclinic/commit/f3c74834e31079f69855e9c9eddb34fceb40a8d9) | Validate visit description length |
| 2026-09-29 | [3c7ab98a](https://github.com/spring-projects/spring-petclinic/commit/3c7ab98ae7ebb433fad746ea891fd97f5103671b) | Prevent HTTP 500 when owner city/address exceed column length |
| 2026-08-26 | [818c4136](https://github.com/spring-projects/spring-petclinic/commit/818c4136ea971c21674525f9053de0d9c7ad8cfe) | docs: Fix formatting in Docker container instructions |
| 2026-08-26 | [676db045](https://github.com/spring-projects/spring-petclinic/commit/676db04515ee5f289641cea6cb379dc02b40f67f) | Fix persisted pet association and enforce pet name length |
| 2026-07-30 | [88e37c15](https://github.com/spring-projects/spring-petclinic/commit/88e37c15cf6fc8490b01bc3e8e2c800cec1ac272) | issue #2584: fix relation "unique_owner_pet_name" already exists in PostgreSQL |
| 2026-07-30 | [bb37aad8](https://github.com/spring-projects/spring-petclinic/commit/bb37aad8c332264723817d855e8b3b96b7c392bc) | fix: normalize whitespace in owner search |
| 2026-07-30 | [0f6e8614](https://github.com/spring-projects/spring-petclinic/commit/0f6e8614047bd74cf6223b4d8a858d2ed2824f8a) | i18n: add Japanese translation |
| 2026-07-16 | [f182358d](https://github.com/spring-projects/spring-petclinic/commit/f182358d02e4a68e52bdbabf55ca7800288511e7) | i18n: add Hindi translation |
| 2026-07-16 | [e0db9b18](https://github.com/spring-projects/spring-petclinic/commit/e0db9b184e028d41bcb626f3cbf03a942f67e104) | Enforce unique pet names per owner |
| 2026-07-06 | [51045d16](https://github.com/spring-projects/spring-petclinic/commit/51045d1648dad955df586150c1a1a6e22ef400c2) | test: add WelcomeController test and PetValidator supports() tests |
| 2026-06-19 | [b3ee2c53](https://github.com/spring-projects/spring-petclinic/commit/b3ee2c53e76e9267f03551a7cd36b0983c859c56) | Add test for duplicate pet name during update |
| 2026-06-19 | [b11afec3](https://github.com/spring-projects/spring-petclinic/commit/b11afec3af05e8ff5156566aa014f2036b276647) | Add test for updating pet with same name |
| 2026-06-19 | [1312314e](https://github.com/spring-projects/spring-petclinic/commit/1312314e4ef7493f11596313d40c7ecb8429aed3) | Remove unused Vets object from VetController |
| 2026-06-19 | [9a5d50cf](https://github.com/spring-projects/spring-petclinic/commit/9a5d50cf5343558e12b528f7299af8698fb753fc) | Upgrade to Spring Boot 4.1 |
| 2026-06-07 | [a2c2ef99](https://github.com/spring-projects/spring-petclinic/commit/a2c2ef994340d3970eb6db51247456a51bb161f8) | Register native resource hints for nested db/{h2,mysql,postgres}/ scripts |
| 2026-06-01 | [753d35c2](https://github.com/spring-projects/spring-petclinic/commit/753d35c2f84432d88c0f3b61c9302a16069b78dd) | Validate future visit dates |
| 2026-05-29 | [3c06fbfc](https://github.com/spring-projects/spring-petclinic/commit/3c06fbfc1e42eb40802e0d0ca989bc9226755804) | fix: add @Size validation on Person firstName and lastName |
| 2026-05-26 | [45649e01](https://github.com/spring-projects/spring-petclinic/commit/45649e015752726c9db0e1a33128b367a92a97be) | Improve documentation for running container image |
| 2026-05-20 | [a6efbed7](https://github.com/spring-projects/spring-petclinic/commit/a6efbed773f61a271c071461326940786998722e) | Add missing validation test for Person.lastName |
| 2026-04-20 | [c7ee1704](https://github.com/spring-projects/spring-petclinic/commit/c7ee170434ec3e369fdc9201290ba2ea4c92b557) | Be more careful with allowed fields in binders |
| 2026-04-20 | [f1e0e22b](https://github.com/spring-projects/spring-petclinic/commit/f1e0e22b883e185e680d44b264fb73a8efcff8b9) | Add comment in properties to remind about actuators |
| 2026-03-11 | [edf4db28](https://github.com/spring-projects/spring-petclinic/commit/edf4db28affcc4741c79850a3d95bc3f177b5ff9) | Update MySQL and PostgreSQL Docker images to latest versions |
| 2026-03-11 | [7ba7f844](https://github.com/spring-projects/spring-petclinic/commit/7ba7f8449ed7c0ad12b6d4ba1d66e588a4f9c1e3) | Fixing cyclonedx for gradle |
| 2026-03-11 | [c71ccfd8](https://github.com/spring-projects/spring-petclinic/commit/c71ccfd855d06f7c7ccebbad04e927e1957f269a) | Revert checkstyle to latest v12 |
| 2026-03-11 | [37c7f98b](https://github.com/spring-projects/spring-petclinic/commit/37c7f98bf15483f79520921835dee566b382152b) | Update dependencies and improve test method naming conventions |
| 2026-02-24 | [e3160743](https://github.com/spring-projects/spring-petclinic/commit/e316074300de4761f7b100a21423525e8b8ecdc5) | Set fetch size for Hibernate |
| 2026-02-07 | [a4fcf04c](https://github.com/spring-projects/spring-petclinic/commit/a4fcf04c932031463dc7eb1ed9f1e05b402c13c0) | Fix main method for docker compose |
| 2026-01-02 | [ab1d5364](https://github.com/spring-projects/spring-petclinic/commit/ab1d5364a0a49d260b52bea2bfdfe804d8a36f7a) | Merge pull request #2188 from anirudhasht |
| 2026-01-02 | [f5b8a894](https://github.com/spring-projects/spring-petclinic/commit/f5b8a8945194f271384dd7132f4be03d984c42e8) | Polish "Fix Java version mismatch and clarify Gradle usage in readme" |
| 2026-01-02 | [430b5ff4](https://github.com/spring-projects/spring-petclinic/commit/430b5ff41d2d477c62a3890c33e716f4a1b3062e) | Fix Java version mismatch and clarify Gradle usage in readme |
| 2025-12-30 | [987613eb](https://github.com/spring-projects/spring-petclinic/commit/987613eb4958f25ec3b137fd860cf915f516f0ec) | Polish |
| 2025-12-30 | [5149abbc](https://github.com/spring-projects/spring-petclinic/commit/5149abbc90a6710fdb5e8aa0d0530b093e4a80cd) | Upgrade to native buildtools 0.11.3 |
| 2025-12-30 | [8f5f58cb](https://github.com/spring-projects/spring-petclinic/commit/8f5f58cb01260806700aa71b3d1d3bbe4c8344d4) | Upgrade to Apache Maven 3.9.12 |
| 2025-12-30 | [95f7e82a](https://github.com/spring-projects/spring-petclinic/commit/95f7e82ad5fd16114d4655d29196566d48d0ea9d) | Upgrade to Spring Boot 4.0.1 |
| 2025-12-30 | [2beb2380](https://github.com/spring-projects/spring-petclinic/commit/2beb2380a32ad88cc1c89dbad9235189c803a830) | Remove outdated references to HSQLDB |
| 2025-12-22 | [fd4361b1](https://github.com/spring-projects/spring-petclinic/commit/fd4361b118931e07a7a1bde04750ec32a5fdb56e) | Use snake case physical naming strategy |
| 2025-11-26 | [3e1ce239](https://github.com/spring-projects/spring-petclinic/commit/3e1ce239f4488f20abda24441388a515ea55a815) | Polish |
| 2025-11-26 | [134c5a3f](https://github.com/spring-projects/spring-petclinic/commit/134c5a3f9dae78e4ca3e0ac8c6c236c49695b572) | Use more specific test dependencies |
| 2025-11-26 | [44d5f210](https://github.com/spring-projects/spring-petclinic/commit/44d5f2100b1b829bc9fa10248ee841f5d1b28b2d) | Remove jspecify annotations |
| 2025-11-26 | [a9b7c6b4](https://github.com/spring-projects/spring-petclinic/commit/a9b7c6b4cdaae88a385935679672d040b786a71a) | Use canonical starter name for Boot 4.0 |
| 2025-11-26 | [828940e5](https://github.com/spring-projects/spring-petclinic/commit/828940e5a1bc51ce1e49410bc1dcf6c4139ea51f) | Support building with Java 17 |
| 2025-11-26 | [fc1c7490](https://github.com/spring-projects/spring-petclinic/commit/fc1c7490edb484dddcf39d336422d308925c04a4) | Revert removal of --release 17 |
| 2025-11-25 | [8f08b38f](https://github.com/spring-projects/spring-petclinic/commit/8f08b38f2c8412b9298f63e79e5e830ae247cd6e) | fix: update MySQL user creation for MySQL 8.0+ compatibility |
| 2025-11-25 | [37d53152](https://github.com/spring-projects/spring-petclinic/commit/37d53152a08a5de9d225c7f25f41b77c5d8b3cae) | Upgrade to Spring Boot 4.0.0 |
| 2025-11-12 | [b5a630b1](https://github.com/spring-projects/spring-petclinic/commit/b5a630b1994b5b2f3f590d1c398612cf6b955a59) | Remove outdated wrapper |
| 2025-11-12 | [9725f6d1](https://github.com/spring-projects/spring-petclinic/commit/9725f6d15450cd7838168209cd04b7d446936821) | Upgrade to Gradle 9.2.0 |
| 2025-11-12 | [645c8527](https://github.com/spring-projects/spring-petclinic/commit/645c85278bed6dac6aa2c521cfd07498e7756fb4) | Upgrad to Spring Boot 4.0.0-RC2 |
| 2025-10-14 | [6feeae0f](https://github.com/spring-projects/spring-petclinic/commit/6feeae0f13e0e258eedc99832416b42bb13779b1) | Switch to building the project with Java 25 |
| 2025-10-14 | [7deaa785](https://github.com/spring-projects/spring-petclinic/commit/7deaa78575fa9f967256302cc6a5e2487bb31162) | Upgrade to Gradle 9.1.0 |
| 2025-10-14 | [684adfe2](https://github.com/spring-projects/spring-petclinic/commit/684adfe2ba18bf376046db35ffc23a8dca1bd530) | Merge pull request #2016 from mhalbritter |
| 2025-10-14 | [47be0ea2](https://github.com/spring-projects/spring-petclinic/commit/47be0ea24f3dc33975d8a68173697a144c59a08c) | Upgrade to Spring Boot 4.0.0-M3 |
| 2025-10-14 | [a0aea8e8](https://github.com/spring-projects/spring-petclinic/commit/a0aea8e8f8ccc8ff85e97f418484ca9d0d29012f) | Add NullAway and JSpecify annotations |
| 2025-10-14 | [3aa79e39](https://github.com/spring-projects/spring-petclinic/commit/3aa79e3944ab1b626288f5d0629e61643ab8fb4a) | Upgrade to Spring Boot 4.0.0-M2 |
| 2025-10-14 | [66747e34](https://github.com/spring-projects/spring-petclinic/commit/66747e344ec6d4ec5fce2c603c1b61eeeadda8ff) | feat: enhance error page with localized messages for status codes(1) |
| 2025-10-14 | [b2aee1d1](https://github.com/spring-projects/spring-petclinic/commit/b2aee1d14ac2792be6bbd80f0fc6842227ae187b) | feat: enhance error page with localized messages for status codes |
| 2025-10-14 | [438adfd4](https://github.com/spring-projects/spring-petclinic/commit/438adfd4d8d9e0e9f46fe152b0a34c7d4c026cdb) | docs: update README with note about legacy presentation |
| 2025-10-14 | [cf2931f8](https://github.com/spring-projects/spring-petclinic/commit/cf2931f881cd80786fcd2fbe10d0f68a67f1d25a) | Remove unused imports |
| 2025-10-14 | [196e5aa4](https://github.com/spring-projects/spring-petclinic/commit/196e5aa4b086a047850db2b05976020e725f565a) | docs: capitalize 'JAR' in README for consistency |
| 2025-10-06 | [b26f2352](https://github.com/spring-projects/spring-petclinic/commit/b26f235250627a235a2974a22f2317dbef27338d) | Update to current versions |
| 2025-07-05 | [30aab0ae](https://github.com/spring-projects/spring-petclinic/commit/30aab0ae764ad845b5eedd76028756835fec771f) | Maven and Gradle version upgrades |
| 2025-06-14 | [f9399b7a](https://github.com/spring-projects/spring-petclinic/commit/f9399b7a9fe3a244ba75e83bf2bc6f2cb32b3011) | Fix typo in visits form which caused button to miss its text |
| 2025-06-13 | [67643c41](https://github.com/spring-projects/spring-petclinic/commit/67643c4137eb75bfeb177b427f8459c471bdcbd8) | Remove Reactor workaround for AOT |
| 2025-06-05 | [cefaf55d](https://github.com/spring-projects/spring-petclinic/commit/cefaf55dd124d0635abfe857c3c99a3d3ea62017) | Downgrading to mysql 9.2 |
| 2025-06-05 | [2e61f19c](https://github.com/spring-projects/spring-petclinic/commit/2e61f19c668af15a525b9a615f135f0d4a578fa2) | Updated Copyright to year 2025 |
| 2025-06-05 | [9faad25e](https://github.com/spring-projects/spring-petclinic/commit/9faad25ec3debf4a148d6ff064ba33cea64d706b) | Cleanup maven-enforcer-plugin message |
| 2025-06-05 | [47dfd4f3](https://github.com/spring-projects/spring-petclinic/commit/47dfd4f388f7a3cb92482e09ceb3882ce8e9c56a) | Cleanup Java Classes |
| 2025-06-05 | [142321aa](https://github.com/spring-projects/spring-petclinic/commit/142321aa3ed056eeda0662c1987b76db25b3d736) | Extracted findPetTypes |
| 2025-06-05 | [b21890c1](https://github.com/spring-projects/spring-petclinic/commit/b21890c126176dad14e7985575dbb78e2c6fcf6d) | Aligned postgres properties with mysql properties |
| 2025-06-05 | [d44ad428](https://github.com/spring-projects/spring-petclinic/commit/d44ad428864eec85ce0314a7b447f34c124e8a07) | Upgrading to Spring Boot 3.5 |
| 2025-06-05 | [4a021e4c](https://github.com/spring-projects/spring-petclinic/commit/4a021e4ccf7a48c8d1b5a68485418a49e1fed606) | Upgraded databases |
| 2025-06-05 | [9264c481](https://github.com/spring-projects/spring-petclinic/commit/9264c4813f367ead80d7f62fbaea397926ad8012) | Upgrading gradle wrapper to current version |
| 2025-06-05 | [af864556](https://github.com/spring-projects/spring-petclinic/commit/af8645561b77eb4e7bd49bae1335ffacdb8278cf) | Cleanup HTML files |
| 2025-05-14 | [3a931080](https://github.com/spring-projects/spring-petclinic/commit/3a931080d40e7daf14bd2fdd06204550ca66f6ff) | Remove unused findAll method from OwnerRepository and related test setup |
| 2025-05-06 | [c5af32d5](https://github.com/spring-projects/spring-petclinic/commit/c5af32d5a144bde2aac3741a1f082529d4d50bda) | Internationalization Enhancement |
| 2025-04-22 | [0c88f916](https://github.com/spring-projects/spring-petclinic/commit/0c88f916db87a2a54c3cfa235d635248d400808b) | Adding strings for all other languages |
| 2025-03-27 | [332abbcb](https://github.com/spring-projects/spring-petclinic/commit/332abbcb8a37bf5430c0927b2109a04cc8ac0e93) | Note about windows shell |
| 2025-03-26 | [d7cc02f3](https://github.com/spring-projects/spring-petclinic/commit/d7cc02f3d7dc1205128f40dc433b2dfcfa1fca51) | Use the java.util List.of() instead of the AssetJ Lists class |
| 2025-03-26 | [fceca775](https://github.com/spring-projects/spring-petclinic/commit/fceca7754ad5e529c9da62f06be3150e5a7d5fde) | Associating a <label> with a form control |
| 2025-03-26 | [7f1af268](https://github.com/spring-projects/spring-petclinic/commit/7f1af268ec0fc13d27f19b8d3fb58f0011fd1509) | Remove unnecessary @Autowired annotation from the PetTypeFormatter |
| 2025-03-01 | [2aa53f92](https://github.com/spring-projects/spring-petclinic/commit/2aa53f929d32b0d41e0fe0391b8385eabe9a3432) | Fix pet update functionality |
| 2025-02-12 | [6328d2c9](https://github.com/spring-projects/spring-petclinic/commit/6328d2c9dc8eb2c367c6a613a1ae959c994003c7) | Add DCO to README |
| 2025-02-12 | [7bce2027](https://github.com/spring-projects/spring-petclinic/commit/7bce202762cf793ad5c51cb71678a1a2b05236ff) | Add dco config |
| 2025-02-04 | [aa2273e9](https://github.com/spring-projects/spring-petclinic/commit/aa2273e955c3a5e9d17201c0f81ad3d25b602a08) | Make sure MySQL test app works |
| 2025-02-04 | [1f89996e](https://github.com/spring-projects/spring-petclinic/commit/1f89996e1ff53eb0d3990bbb68e382b118b1b556) | Update Spring Boot to 3.4.2 |
| 2025-02-04 | [73d73609](https://github.com/spring-projects/spring-petclinic/commit/73d73609b5dafb11e070f19150f66a4fc679d314) | Use Java Streams to sort the Specialty objects by their name |
| 2025-02-04 | [b46b97a3](https://github.com/spring-projects/spring-petclinic/commit/b46b97a3e702c2f3bf03d85ef5d9d593ab9297dc) | Remove unused Transactional import |
| 2024-12-17 | [6148ddd9](https://github.com/spring-projects/spring-petclinic/commit/6148ddd9671ccab86a3f0ae2dfa77d833b713ee8) | Uses the date property of the Visit entity |
| 2024-12-17 | [ee8f8dcd](https://github.com/spring-projects/spring-petclinic/commit/ee8f8dcdad3f3c8195ec57894411d160dd9826f0) | Migrate Spring links for issues from Jira to GitHub |
| 2024-12-04 | [22caee3d](https://github.com/spring-projects/spring-petclinic/commit/22caee3d036b6ec34d6045dc7354185919a9d4fc) | feat: add Persian and Turkish localization files for application messages |
| 2024-11-28 | [42e2c74b](https://github.com/spring-projects/spring-petclinic/commit/42e2c74b0bcccd3f547b33ce9856a615c3a821b8) | Add a Dockerfile for dev environments other than codespaces |
