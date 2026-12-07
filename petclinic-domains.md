# PetClinic functional domains v40

Pinned source revision: 1a87d2987d2cb7bd4247859db286b068cad1c40c. These are IDE-defined responsibilities, not official upstream modules. 81 files, 641 coordinates, 722 unchanged replay events. Primary file counts sum to 81; member file counts overlap. Each coordinate belongs to exactly one domain; tests remain in the functionality they verify except cross-domain test scaffolding and integration verification. Mixed-purpose blocks retain one predominant responsibility rather than duplicating or subdividing them.

| Functional domain | Primary files | Member files | Coordinates |
|---|---:|---:|---:|
| Build & tooling | 4 | 4 | 34 |
| Core entities | 4 | 4 | 24 |
| Database schema | 3 | 3 | 48 |
| Database seeding | 3 | 3 | 21 |
| Owner management | 9 | 11 | 80 |
| Pet management | 5 | 8 | 53 |
| Pet type management | 4 | 7 | 31 |
| Visit management | 4 | 8 | 43 |
| Veterinarian management | 9 | 10 | 52 |
| Validation | 3 | 10 | 59 |
| Shared presentation | 6 | 7 | 32 |
| Styling | 4 | 4 | 49 |
| Internationalization | 3 | 5 | 20 |
| Error handling | 4 | 5 | 20 |
| Application bootstrap | 3 | 3 | 9 |
| Environment configuration | 5 | 5 | 8 |
| Caching | 1 | 2 | 6 |
| Integration verification | 7 | 7 | 52 |

## Mixed-domain files

### src/main/java/org/springframework/samples/petclinic/owner/Pet.java

Primary: Pet management

| Source range | Block | Assigned domain |
|---|---|---|
| 16–16 | Package declaration | Pet management |
| 18–34 | Imports | Pet management |
| 44–46 | Pet | Pet management |
| 48–50 | birthDate | Pet management |
| 52–54 | type | Pet type management |
| 56–59 | visits | Visit management |
| 61–63 | setBirthDate() | Pet management |
| 65–67 | getBirthDate() | Pet management |
| 69–71 | getType() | Pet type management |
| 73–75 | setType() | Pet type management |
| 77–79 | getVisits() | Visit management |
| 81–83 | addVisit() | Visit management |

### src/main/java/org/springframework/samples/petclinic/owner/Owner.java

Primary: Owner management

| Source range | Block | Assigned domain |
|---|---|---|
| 16–16 | Package declaration | Owner management |
| 18–36 | Imports | Owner management |
| 48–50 | Owner | Owner management |
| 52–55 | address | Owner management |
| 57–60 | city | Owner management |
| 62–65 | telephone | Owner management |
| 67–70 | pets | Pet management |
| 72–74 | getAddress() | Owner management |
| 76–78 | setAddress() | Owner management |
| 80–82 | getCity() | Owner management |
| 84–86 | setCity() | Owner management |
| 88–90 | getTelephone() | Owner management |
| 92–94 | setTelephone() | Owner management |
| 96–98 | getPets() | Pet management |
| 100–113 | addPet() | Pet management |
| 120–122 | getPet() | Pet management |
| 129–139 | getPet() | Pet management |
| 147–157 | getPet() | Pet management |
| 159–169 | toString() | Owner management |
| 176–186 | addVisit() | Visit management |

### src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java

Primary: Owner management

| Source range | Block | Assigned domain |
|---|---|---|
| 16–16 | Package declaration | Owner management |
| 18–39 | Imports | Owner management |
| 48–49 | OwnerController | Owner management |
| 51–51 | VIEWS_OWNER_CREATE_OR_UPDATE_FORM | Owner management |
| 53–53 | owners | Owner management |
| 55–57 | OwnerController() | Owner management |
| 59–62 | setAllowedFields() | Validation |
| 64–70 | findOwner() | Owner management |
| 72–75 | initCreationForm() | Owner management |
| 77–87 | processCreationForm() | Owner management |
| 89–92 | initFindForm() | Owner management |
| 94–130 | processFindForm() | Owner management |
| 132–139 | addPaginationModel() | Owner management |
| 141–146 | findPaginatedForOwnersLastName() | Owner management |
| 148–151 | initUpdateOwnerForm() | Owner management |
| 153–171 | processUpdateOwnerForm() | Owner management |
| 178–186 | showOwner() | Owner management |

### src/main/java/org/springframework/samples/petclinic/owner/PetController.java

Primary: Pet management

| Source range | Block | Assigned domain |
|---|---|---|
| 16–16 | Package declaration | Pet management |
| 18–39 | Imports | Pet management |
| 47–49 | PetController | Pet management |
| 51–51 | VIEWS_PETS_CREATE_OR_UPDATE_FORM | Pet management |
| 53–53 | owners | Pet management |
| 55–55 | types | Pet type management |
| 57–60 | PetController() | Pet management |
| 62–65 | populatePetTypes() | Pet type management |
| 67–73 | findOwner() | Owner management |
| 75–87 | findPet() | Pet management |
| 89–92 | initOwnerBinder() | Validation |
| 94–98 | initPetBinder() | Validation |
| 100–105 | initCreationForm() | Pet management |
| 107–137 | processCreationForm() | Pet management |
| 139–142 | initUpdateForm() | Pet management |
| 144–179 | processUpdateForm() | Pet management |
| 186–200 | updatePetDetails() | Pet management |
| 202–205 | isDuplicatePetNameViolation() | Validation |

### src/main/resources/templates/owners/ownerDetails.html

Primary: Owner management

| Source range | Block | Assigned domain |
|---|---|---|
| 1–3 | <!DOCTYPE html> | Owner management |
| 5–7 | <body> | Owner management |
| 9–11 | <div th:if="${message}" class="alert alert-success" id="success-m | Owner management |
| 13–15 | <div th:if="${error}" class="alert alert-danger" id="error-messag | Error handling |
| 17–44 | <table class="table table-striped" th:object="${owner}"> | Owner management |
| 46–59 | <table class="table table-striped"> | Pet management |
| 60–79 | <table class="table-condensed"> | Visit management |
| 80–96 | <script> | Owner management |

### src/main/java/org/springframework/samples/petclinic/owner/VisitController.java

Primary: Visit management

| Source range | Block | Assigned domain |
|---|---|---|
| 16–16 | Package declaration | Visit management |
| 18–32 | Imports | Visit management |
| 42–43 | VisitController | Visit management |
| 45–45 | owners | Visit management |
| 47–49 | VisitController() | Visit management |
| 51–54 | setAllowedFields() | Validation |
| 63–81 | loadPetWithVisit() | Visit management |
| 83–86 | minVisitDate() | Visit management |
| 90–93 | initNewVisitForm() | Visit management |
| 97–112 | processNewVisitForm() | Visit management |

### src/main/resources/application.properties

Primary: Environment configuration

| Source range | Block | Assigned domain |
|---|---|---|
| 1–4 | database=h2 | Environment configuration |
| 6–7 | spring.thymeleaf.mode=HTML | Shared presentation |
| 9–13 | spring.jpa.hibernate.ddl-auto=none | Environment configuration |
| 15–16 | spring.messages.basename=messages/messages | Internationalization |
| 18–21 | management.endpoints.web.exposure.include=* | Environment configuration |
| 23–26 | logging.level.org.springframework=INFO | Environment configuration |
| 28–29 | spring.web.resources.cache.cachecontrol.max-age=12h | Caching |

### src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java

Primary: Owner management

| Source range | Block | Assigned domain |
|---|---|---|
| 17–17 | Package declaration | Owner management |
| 19–52 | Imports | Owner management |
| 60–63 | OwnerControllerTests | Owner management |
| 65–65 | TEST_OWNER_ID | Owner management |
| 67–68 | mockMvc | Owner management |
| 70–71 | owners | Owner management |
| 73–90 | george() | Owner management |
| 92–104 | setup() | Owner management |
| 106–112 | initCreationForm() | Owner management |
| 114–123 | processCreationFormSuccess() | Owner management |
| 125–134 | processCreationFormHasErrors() | Validation |
| 136–149 | processCreationFormRejectsCityLongerThanColumn() | Validation |
| 151–164 | processCreationFormRejectsAddressLongerThanColumn() | Validation |
| 166–172 | initFindForm() | Owner management |
| 174–179 | processFindFormSuccess() | Owner management |
| 181–188 | processFindFormRedirectsOutOfBoundsPageToFirstPage() | Owner management |
| 190–197 | processFindFormByLastName() | Owner management |
| 199–211 | processFindFormIgnoresSurroundingWhitespace() | Owner management |
| 213–223 | processFindFormWithWhitespaceOnlyLastNameReturnsAllOwners() | Owner management |
| 225–235 | processFindFormNoOwnersFound() | Owner management |
| 237–248 | initUpdateOwnerForm() | Owner management |
| 250–260 | processUpdateOwnerFormSuccess() | Owner management |
| 262–267 | processUpdateOwnerFormUnchangedSuccess() | Owner management |
| 269–281 | processUpdateOwnerFormHasErrors() | Validation |
| 283–296 | showOwner() | Owner management |
| 298–316 | processUpdateOwnerFormWithIdMismatch() | Validation |

### src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java

Primary: Pet management

| Source range | Block | Assigned domain |
|---|---|---|
| 17–17 | Package declaration | Pet management |
| 19–43 | Imports | Pet management |
| 51–55 | PetControllerTests | Pet management |
| 57–57 | TEST_OWNER_ID | Pet management |
| 59–59 | TEST_PET_ID | Pet management |
| 61–62 | mockMvc | Pet management |
| 64–65 | owners | Pet management |
| 67–68 | types | Pet management |
| 70–87 | setup() | Pet management |
| 89–95 | initCreationForm() | Pet management |
| 97–105 | processCreationFormSuccess() | Pet management |
| 107–108 | ProcessCreationFormHasErrors | Validation |
| 110–121 | processCreationFormWithBlankName() | Validation |
| 123–134 | processCreationFormWithDuplicateName() | Validation |
| 136–147 | processCreationFormWithMissingPetType() | Validation |
| 149–163 | processCreationFormWithInvalidBirthDate() | Validation |
| 165–179 | processCreationFormWithDataIntegrityViolation() | Validation |
| 181–187 | initUpdateForm() | Pet management |
| 191–199 | processUpdateFormSuccess() | Pet management |
| 201–212 | processUpdateFormWithSameName() | Pet management |
| 214–215 | ProcessUpdateFormHasErrors | Validation |
| 217–230 | processUpdateFormWithDuplicateName() | Validation |
| 232–242 | processUpdateFormWithInvalidBirthDate() | Validation |
| 244–254 | processUpdateFormWithBlankName() | Validation |
| 256–270 | processUpdateFormWithDataIntegrityViolation() | Validation |

### src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java

Primary: Visit management

| Source range | Block | Assigned domain |
|---|---|---|
| 17–17 | Package declaration | Visit management |
| 19–36 | Imports | Visit management |
| 44–47 | VisitControllerTests | Visit management |
| 49–49 | TEST_OWNER_ID | Visit management |
| 51–51 | TEST_PET_ID | Visit management |
| 53–54 | mockMvc | Visit management |
| 56–57 | owners | Visit management |
| 59–66 | init() | Visit management |
| 68–73 | initNewVisitForm() | Visit management |
| 75–84 | processNewVisitFormSuccess() | Visit management |
| 86–94 | processNewVisitFormHasErrors() | Validation |
| 96–107 | processNewVisitFormHasErrorsWhenVisitDateIsNotInFuture() | Validation |
| 109–119 | processNewVisitFormHasErrorsWhenDescriptionIsTooLong() | Validation |

### src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java

Primary: Integration verification

| Source range | Block | Assigned domain |
|---|---|---|
| 17–17 | Package declaration | Integration verification |
| 19–30 | Imports | Integration verification |
| 32–33 | PetClinicIntegrationTests | Integration verification |
| 35–36 | port | Integration verification |
| 38–39 | vets | Integration verification |
| 41–45 | findAll() | Integration verification |
| 47–52 | ownerDetails() | Integration verification |
| 54–59 | ownerList() | Integration verification |
| 61–70 | petFormLocalization() | Internationalization |
| 72–81 | visitFormLocalization() | Internationalization |
| 83–85 | main() | Integration verification |

### src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java

Primary: Integration verification

| Source range | Block | Assigned domain |
|---|---|---|
| 17–17 | Package declaration | Integration verification |
| 19–42 | Imports | Integration verification |
| 72–76 | ClinicServiceTests | Integration verification |
| 78–79 | owners | Owner management |
| 81–82 | types | Pet type management |
| 84–85 | vets | Veterinarian management |
| 87–87 | unpaged() | Integration verification |
| 89–96 | shouldFindOwnersByLastName() | Owner management |
| 98–107 | shouldFindSingleOwnerWithPet() | Pet management |
| 109–126 | shouldInsertOwner() | Owner management |
| 128–145 | shouldUpdateOwner() | Owner management |
| 147–155 | shouldFindAllPetTypes() | Pet type management |
| 157–183 | shouldInsertPetIntoDatabaseAndGenerateId() | Pet management |
| 185–204 | shouldUpdatePetName() | Pet management |
| 206–215 | shouldFindVets() | Veterinarian management |
| 217–235 | shouldAddNewVisitForPet() | Visit management |
| 237–251 | shouldFindVisitsByPetId() | Visit management |
| 253–277 | shouldFailToInsertDuplicatePetNameForSameOwner() | Validation |
| 279–313 | shouldAllowSamePetNameForDifferentOwners() | Validation |

## Complete inventory

| File | Primary domain | Coordinates |
|---|---|---:|
| pom.xml | Build & tooling | 19 |
| settings.gradle | Build & tooling | 1 |
| build.gradle | Build & tooling | 13 |
| gradle.properties | Build & tooling | 1 |
| src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java | Core entities | 7 |
| src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java | Core entities | 7 |
| src/main/java/org/springframework/samples/petclinic/model/Person.java | Core entities | 9 |
| src/main/resources/db/h2/schema.sql | Database schema | 26 |
| src/main/resources/db/mysql/schema.sql | Database schema | 7 |
| src/main/resources/db/postgres/schema.sql | Database schema | 15 |
| src/main/java/org/springframework/samples/petclinic/owner/PetType.java | Pet type management | 3 |
| src/main/resources/db/h2/data.sql | Database seeding | 7 |
| src/main/resources/db/mysql/data.sql | Database seeding | 7 |
| src/main/resources/db/postgres/data.sql | Database seeding | 7 |
| src/main/java/org/springframework/samples/petclinic/owner/Visit.java | Visit management | 10 |
| src/main/java/org/springframework/samples/petclinic/owner/Pet.java | Pet management | 12 |
| src/main/java/org/springframework/samples/petclinic/owner/Owner.java | Owner management | 20 |
| src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java | Owner management | 5 |
| src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java | Pet type management | 4 |
| src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | Pet type management | 7 |
| src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java | Validation | 7 |
| src/main/resources/templates/fragments/inputField.html | Shared presentation | 5 |
| src/main/resources/templates/fragments/layout.html | Shared presentation | 9 |
| src/main/resources/templates/fragments/selectField.html | Shared presentation | 5 |
| src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | Owner management | 17 |
| src/main/java/org/springframework/samples/petclinic/owner/PetController.java | Pet management | 18 |
| src/main/resources/templates/owners/createOrUpdateOwnerForm.html | Owner management | 4 |
| src/main/resources/templates/owners/findOwners.html | Owner management | 6 |
| src/main/resources/templates/owners/ownerDetails.html | Owner management | 8 |
| src/main/resources/templates/owners/ownersList.html | Owner management | 4 |
| src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | Visit management | 10 |
| src/main/java/org/springframework/samples/petclinic/vet/Specialty.java | Veterinarian management | 3 |
| src/main/resources/templates/pets/createOrUpdatePetForm.html | Pet management | 6 |
| src/main/resources/templates/pets/createOrUpdateVisitForm.html | Visit management | 7 |
| src/main/java/org/springframework/samples/petclinic/vet/Vet.java | Veterinarian management | 8 |
| src/main/java/org/springframework/samples/petclinic/vet/Vets.java | Veterinarian management | 5 |
| src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | Veterinarian management | 5 |
| src/main/java/org/springframework/samples/petclinic/vet/VetController.java | Veterinarian management | 9 |
| src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | Application bootstrap | 4 |
| src/main/resources/templates/vets/vetList.html | Veterinarian management | 4 |
| src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java | Application bootstrap | 4 |
| src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java | Caching | 5 |
| src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | Internationalization | 5 |
| src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java | Shared presentation | 4 |
| src/main/java/org/springframework/samples/petclinic/system/CrashController.java | Error handling | 4 |
| src/main/resources/templates/error.html | Error handling | 2 |
| src/main/resources/templates/welcome.html | Shared presentation | 3 |
| docker-compose.yml | Environment configuration | 1 |
| src/main/java/org/springframework/samples/petclinic/model/package-info.java | Core entities | 1 |
| src/main/java/org/springframework/samples/petclinic/owner/package-info.java | Owner management | 1 |
| src/main/java/org/springframework/samples/petclinic/package-info.java | Application bootstrap | 1 |
| src/main/java/org/springframework/samples/petclinic/system/package-info.java | Environment configuration | 1 |
| src/main/java/org/springframework/samples/petclinic/vet/package-info.java | Veterinarian management | 1 |
| src/main/resources/application-mysql.properties | Environment configuration | 1 |
| src/main/resources/application-postgres.properties | Environment configuration | 1 |
| src/main/resources/application.properties | Environment configuration | 7 |
| src/main/resources/messages/messages.properties | Internationalization | 1 |
| src/main/scss/header.scss | Styling | 8 |
| src/main/scss/petclinic.scss | Styling | 26 |
| src/main/scss/responsive.scss | Styling | 7 |
| src/main/scss/typography.scss | Styling | 8 |
| src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java | Validation | 7 |
| src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java | Integration verification | 8 |
| src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java | Integration verification | 5 |
| src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | Owner management | 26 |
| src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java | Pet management | 5 |
| src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | Pet management | 25 |
| src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java | Pet type management | 10 |
| src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | Validation | 19 |
| src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | Visit management | 13 |
| src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java | Integration verification | 6 |
| src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | Integration verification | 11 |
| src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | Integration verification | 16 |
| src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | Integration verification | 19 |
| src/test/java/org/springframework/samples/petclinic/service/EntityUtils.java | Integration verification | 4 |
| src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java | Error handling | 8 |
| src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java | Error handling | 5 |
| src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java | Internationalization | 11 |
| src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java | Shared presentation | 5 |
| src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | Veterinarian management | 11 |
| src/test/java/org/springframework/samples/petclinic/vet/VetTests.java | Veterinarian management | 4 |

## Verification

- All 18 domains populated; 641 unique coordinate IDs, 81 physical files, 722 replay events, 12 mixed-domain files.
- All 1,444 forward and reverse transitions passed simulated DOM tests. Scoped map membership checked for all 18 domains; mixed-file selection switches scope correctly; older saved scope labels migrate using the selected block.
- Existing replay plan, exact source text, dependency ordering, technical-layer colors, and nanoGPT application unchanged. Connection navigation/restore, inline copy, and Close all tabs also passed regression checks.
- Domain choices are reviewed educational classifications; multi-purpose blocks have a predominant domain rather than duplicate coordinates. Live-browser visual verification remains outstanding.
