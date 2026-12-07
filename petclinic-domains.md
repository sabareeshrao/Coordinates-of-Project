# PetClinic functional domains v42

Display titles are simplified for learning; stable internal domain IDs, assignments, colors and replay data are unchanged.

Pinned source revision: 1a87d2987d2cb7bd4247859db286b068cad1c40c. These are IDE-defined responsibilities, not official upstream modules. 81 files, 641 coordinates, 722 unchanged replay events. Primary file counts sum to 81; member file counts overlap. Each coordinate belongs to exactly one domain; tests remain in the functionality they verify except cross-domain test scaffolding and integration verification. Mixed-purpose blocks retain one predominant responsibility rather than duplicating or subdividing them.

| Functional domain | Primary files | Member files | Coordinates |
|---|---:|---:|---:|
| Project Setup | 4 | 4 | 34 |
| Base Data Models | 4 | 4 | 24 |
| Database Structure | 3 | 3 | 48 |
| Initial Database Data | 3 | 3 | 21 |
| Pet Owner Management | 9 | 11 | 80 |
| Pet Management | 5 | 8 | 53 |
| Pet Categories | 4 | 7 | 31 |
| Vet Appointments | 4 | 8 | 43 |
| Veterinarian Directory | 9 | 10 | 52 |
| Input Validation | 3 | 10 | 59 |
| Reusable UI Components | 6 | 7 | 32 |
| Website Styling | 4 | 4 | 49 |
| Language Support | 3 | 5 | 20 |
| Error Handling | 4 | 5 | 20 |
| Application Startup | 3 | 3 | 9 |
| Application Settings | 5 | 5 | 8 |
| Data Caching | 1 | 2 | 6 |
| Integration Testing | 7 | 7 | 52 |

## Mixed-domain files

### src/main/java/org/springframework/samples/petclinic/owner/Pet.java

Primary: Pet Management

| Source range | Block | Assigned domain |
|---|---|---|
| 16–16 | Package declaration | Pet Management |
| 18–34 | Imports | Pet Management |
| 44–46 | Pet | Pet Management |
| 48–50 | birthDate | Pet Management |
| 52–54 | type | Pet Categories |
| 56–59 | visits | Vet Appointments |
| 61–63 | setBirthDate() | Pet Management |
| 65–67 | getBirthDate() | Pet Management |
| 69–71 | getType() | Pet Categories |
| 73–75 | setType() | Pet Categories |
| 77–79 | getVisits() | Vet Appointments |
| 81–83 | addVisit() | Vet Appointments |

### src/main/java/org/springframework/samples/petclinic/owner/Owner.java

Primary: Pet Owner Management

| Source range | Block | Assigned domain |
|---|---|---|
| 16–16 | Package declaration | Pet Owner Management |
| 18–36 | Imports | Pet Owner Management |
| 48–50 | Owner | Pet Owner Management |
| 52–55 | address | Pet Owner Management |
| 57–60 | city | Pet Owner Management |
| 62–65 | telephone | Pet Owner Management |
| 67–70 | pets | Pet Management |
| 72–74 | getAddress() | Pet Owner Management |
| 76–78 | setAddress() | Pet Owner Management |
| 80–82 | getCity() | Pet Owner Management |
| 84–86 | setCity() | Pet Owner Management |
| 88–90 | getTelephone() | Pet Owner Management |
| 92–94 | setTelephone() | Pet Owner Management |
| 96–98 | getPets() | Pet Management |
| 100–113 | addPet() | Pet Management |
| 120–122 | getPet() | Pet Management |
| 129–139 | getPet() | Pet Management |
| 147–157 | getPet() | Pet Management |
| 159–169 | toString() | Pet Owner Management |
| 176–186 | addVisit() | Vet Appointments |

### src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java

Primary: Pet Owner Management

| Source range | Block | Assigned domain |
|---|---|---|
| 16–16 | Package declaration | Pet Owner Management |
| 18–39 | Imports | Pet Owner Management |
| 48–49 | OwnerController | Pet Owner Management |
| 51–51 | VIEWS_OWNER_CREATE_OR_UPDATE_FORM | Pet Owner Management |
| 53–53 | owners | Pet Owner Management |
| 55–57 | OwnerController() | Pet Owner Management |
| 59–62 | setAllowedFields() | Input Validation |
| 64–70 | findOwner() | Pet Owner Management |
| 72–75 | initCreationForm() | Pet Owner Management |
| 77–87 | processCreationForm() | Pet Owner Management |
| 89–92 | initFindForm() | Pet Owner Management |
| 94–130 | processFindForm() | Pet Owner Management |
| 132–139 | addPaginationModel() | Pet Owner Management |
| 141–146 | findPaginatedForOwnersLastName() | Pet Owner Management |
| 148–151 | initUpdateOwnerForm() | Pet Owner Management |
| 153–171 | processUpdateOwnerForm() | Pet Owner Management |
| 178–186 | showOwner() | Pet Owner Management |

### src/main/java/org/springframework/samples/petclinic/owner/PetController.java

Primary: Pet Management

| Source range | Block | Assigned domain |
|---|---|---|
| 16–16 | Package declaration | Pet Management |
| 18–39 | Imports | Pet Management |
| 47–49 | PetController | Pet Management |
| 51–51 | VIEWS_PETS_CREATE_OR_UPDATE_FORM | Pet Management |
| 53–53 | owners | Pet Management |
| 55–55 | types | Pet Categories |
| 57–60 | PetController() | Pet Management |
| 62–65 | populatePetTypes() | Pet Categories |
| 67–73 | findOwner() | Pet Owner Management |
| 75–87 | findPet() | Pet Management |
| 89–92 | initOwnerBinder() | Input Validation |
| 94–98 | initPetBinder() | Input Validation |
| 100–105 | initCreationForm() | Pet Management |
| 107–137 | processCreationForm() | Pet Management |
| 139–142 | initUpdateForm() | Pet Management |
| 144–179 | processUpdateForm() | Pet Management |
| 186–200 | updatePetDetails() | Pet Management |
| 202–205 | isDuplicatePetNameViolation() | Input Validation |

### src/main/resources/templates/owners/ownerDetails.html

Primary: Pet Owner Management

| Source range | Block | Assigned domain |
|---|---|---|
| 1–3 | <!DOCTYPE html> | Pet Owner Management |
| 5–7 | <body> | Pet Owner Management |
| 9–11 | <div th:if="${message}" class="alert alert-success" id="success-m | Pet Owner Management |
| 13–15 | <div th:if="${error}" class="alert alert-danger" id="error-messag | Error Handling |
| 17–44 | <table class="table table-striped" th:object="${owner}"> | Pet Owner Management |
| 46–59 | <table class="table table-striped"> | Pet Management |
| 60–79 | <table class="table-condensed"> | Vet Appointments |
| 80–96 | <script> | Pet Owner Management |

### src/main/java/org/springframework/samples/petclinic/owner/VisitController.java

Primary: Vet Appointments

| Source range | Block | Assigned domain |
|---|---|---|
| 16–16 | Package declaration | Vet Appointments |
| 18–32 | Imports | Vet Appointments |
| 42–43 | VisitController | Vet Appointments |
| 45–45 | owners | Vet Appointments |
| 47–49 | VisitController() | Vet Appointments |
| 51–54 | setAllowedFields() | Input Validation |
| 63–81 | loadPetWithVisit() | Vet Appointments |
| 83–86 | minVisitDate() | Vet Appointments |
| 90–93 | initNewVisitForm() | Vet Appointments |
| 97–112 | processNewVisitForm() | Vet Appointments |

### src/main/resources/application.properties

Primary: Application Settings

| Source range | Block | Assigned domain |
|---|---|---|
| 1–4 | database=h2 | Application Settings |
| 6–7 | spring.thymeleaf.mode=HTML | Reusable UI Components |
| 9–13 | spring.jpa.hibernate.ddl-auto=none | Application Settings |
| 15–16 | spring.messages.basename=messages/messages | Language Support |
| 18–21 | management.endpoints.web.exposure.include=* | Application Settings |
| 23–26 | logging.level.org.springframework=INFO | Application Settings |
| 28–29 | spring.web.resources.cache.cachecontrol.max-age=12h | Data Caching |

### src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java

Primary: Pet Owner Management

| Source range | Block | Assigned domain |
|---|---|---|
| 17–17 | Package declaration | Pet Owner Management |
| 19–52 | Imports | Pet Owner Management |
| 60–63 | OwnerControllerTests | Pet Owner Management |
| 65–65 | TEST_OWNER_ID | Pet Owner Management |
| 67–68 | mockMvc | Pet Owner Management |
| 70–71 | owners | Pet Owner Management |
| 73–90 | george() | Pet Owner Management |
| 92–104 | setup() | Pet Owner Management |
| 106–112 | initCreationForm() | Pet Owner Management |
| 114–123 | processCreationFormSuccess() | Pet Owner Management |
| 125–134 | processCreationFormHasErrors() | Input Validation |
| 136–149 | processCreationFormRejectsCityLongerThanColumn() | Input Validation |
| 151–164 | processCreationFormRejectsAddressLongerThanColumn() | Input Validation |
| 166–172 | initFindForm() | Pet Owner Management |
| 174–179 | processFindFormSuccess() | Pet Owner Management |
| 181–188 | processFindFormRedirectsOutOfBoundsPageToFirstPage() | Pet Owner Management |
| 190–197 | processFindFormByLastName() | Pet Owner Management |
| 199–211 | processFindFormIgnoresSurroundingWhitespace() | Pet Owner Management |
| 213–223 | processFindFormWithWhitespaceOnlyLastNameReturnsAllOwners() | Pet Owner Management |
| 225–235 | processFindFormNoOwnersFound() | Pet Owner Management |
| 237–248 | initUpdateOwnerForm() | Pet Owner Management |
| 250–260 | processUpdateOwnerFormSuccess() | Pet Owner Management |
| 262–267 | processUpdateOwnerFormUnchangedSuccess() | Pet Owner Management |
| 269–281 | processUpdateOwnerFormHasErrors() | Input Validation |
| 283–296 | showOwner() | Pet Owner Management |
| 298–316 | processUpdateOwnerFormWithIdMismatch() | Input Validation |

### src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java

Primary: Pet Management

| Source range | Block | Assigned domain |
|---|---|---|
| 17–17 | Package declaration | Pet Management |
| 19–43 | Imports | Pet Management |
| 51–55 | PetControllerTests | Pet Management |
| 57–57 | TEST_OWNER_ID | Pet Management |
| 59–59 | TEST_PET_ID | Pet Management |
| 61–62 | mockMvc | Pet Management |
| 64–65 | owners | Pet Management |
| 67–68 | types | Pet Management |
| 70–87 | setup() | Pet Management |
| 89–95 | initCreationForm() | Pet Management |
| 97–105 | processCreationFormSuccess() | Pet Management |
| 107–108 | ProcessCreationFormHasErrors | Input Validation |
| 110–121 | processCreationFormWithBlankName() | Input Validation |
| 123–134 | processCreationFormWithDuplicateName() | Input Validation |
| 136–147 | processCreationFormWithMissingPetType() | Input Validation |
| 149–163 | processCreationFormWithInvalidBirthDate() | Input Validation |
| 165–179 | processCreationFormWithDataIntegrityViolation() | Input Validation |
| 181–187 | initUpdateForm() | Pet Management |
| 191–199 | processUpdateFormSuccess() | Pet Management |
| 201–212 | processUpdateFormWithSameName() | Pet Management |
| 214–215 | ProcessUpdateFormHasErrors | Input Validation |
| 217–230 | processUpdateFormWithDuplicateName() | Input Validation |
| 232–242 | processUpdateFormWithInvalidBirthDate() | Input Validation |
| 244–254 | processUpdateFormWithBlankName() | Input Validation |
| 256–270 | processUpdateFormWithDataIntegrityViolation() | Input Validation |

### src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java

Primary: Vet Appointments

| Source range | Block | Assigned domain |
|---|---|---|
| 17–17 | Package declaration | Vet Appointments |
| 19–36 | Imports | Vet Appointments |
| 44–47 | VisitControllerTests | Vet Appointments |
| 49–49 | TEST_OWNER_ID | Vet Appointments |
| 51–51 | TEST_PET_ID | Vet Appointments |
| 53–54 | mockMvc | Vet Appointments |
| 56–57 | owners | Vet Appointments |
| 59–66 | init() | Vet Appointments |
| 68–73 | initNewVisitForm() | Vet Appointments |
| 75–84 | processNewVisitFormSuccess() | Vet Appointments |
| 86–94 | processNewVisitFormHasErrors() | Input Validation |
| 96–107 | processNewVisitFormHasErrorsWhenVisitDateIsNotInFuture() | Input Validation |
| 109–119 | processNewVisitFormHasErrorsWhenDescriptionIsTooLong() | Input Validation |

### src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java

Primary: Integration Testing

| Source range | Block | Assigned domain |
|---|---|---|
| 17–17 | Package declaration | Integration Testing |
| 19–30 | Imports | Integration Testing |
| 32–33 | PetClinicIntegrationTests | Integration Testing |
| 35–36 | port | Integration Testing |
| 38–39 | vets | Integration Testing |
| 41–45 | findAll() | Integration Testing |
| 47–52 | ownerDetails() | Integration Testing |
| 54–59 | ownerList() | Integration Testing |
| 61–70 | petFormLocalization() | Language Support |
| 72–81 | visitFormLocalization() | Language Support |
| 83–85 | main() | Integration Testing |

### src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java

Primary: Integration Testing

| Source range | Block | Assigned domain |
|---|---|---|
| 17–17 | Package declaration | Integration Testing |
| 19–42 | Imports | Integration Testing |
| 72–76 | ClinicServiceTests | Integration Testing |
| 78–79 | owners | Pet Owner Management |
| 81–82 | types | Pet Categories |
| 84–85 | vets | Veterinarian Directory |
| 87–87 | unpaged() | Integration Testing |
| 89–96 | shouldFindOwnersByLastName() | Pet Owner Management |
| 98–107 | shouldFindSingleOwnerWithPet() | Pet Management |
| 109–126 | shouldInsertOwner() | Pet Owner Management |
| 128–145 | shouldUpdateOwner() | Pet Owner Management |
| 147–155 | shouldFindAllPetTypes() | Pet Categories |
| 157–183 | shouldInsertPetIntoDatabaseAndGenerateId() | Pet Management |
| 185–204 | shouldUpdatePetName() | Pet Management |
| 206–215 | shouldFindVets() | Veterinarian Directory |
| 217–235 | shouldAddNewVisitForPet() | Vet Appointments |
| 237–251 | shouldFindVisitsByPetId() | Vet Appointments |
| 253–277 | shouldFailToInsertDuplicatePetNameForSameOwner() | Input Validation |
| 279–313 | shouldAllowSamePetNameForDifferentOwners() | Input Validation |

## Complete inventory

| File | Primary domain | Coordinates |
|---|---|---:|
| pom.xml | Project Setup | 19 |
| settings.gradle | Project Setup | 1 |
| build.gradle | Project Setup | 13 |
| gradle.properties | Project Setup | 1 |
| src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java | Base Data Models | 7 |
| src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java | Base Data Models | 7 |
| src/main/java/org/springframework/samples/petclinic/model/Person.java | Base Data Models | 9 |
| src/main/resources/db/h2/schema.sql | Database Structure | 26 |
| src/main/resources/db/mysql/schema.sql | Database Structure | 7 |
| src/main/resources/db/postgres/schema.sql | Database Structure | 15 |
| src/main/java/org/springframework/samples/petclinic/owner/PetType.java | Pet Categories | 3 |
| src/main/resources/db/h2/data.sql | Initial Database Data | 7 |
| src/main/resources/db/mysql/data.sql | Initial Database Data | 7 |
| src/main/resources/db/postgres/data.sql | Initial Database Data | 7 |
| src/main/java/org/springframework/samples/petclinic/owner/Visit.java | Vet Appointments | 10 |
| src/main/java/org/springframework/samples/petclinic/owner/Pet.java | Pet Management | 12 |
| src/main/java/org/springframework/samples/petclinic/owner/Owner.java | Pet Owner Management | 20 |
| src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java | Pet Owner Management | 5 |
| src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java | Pet Categories | 4 |
| src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | Pet Categories | 7 |
| src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java | Input Validation | 7 |
| src/main/resources/templates/fragments/inputField.html | Reusable UI Components | 5 |
| src/main/resources/templates/fragments/layout.html | Reusable UI Components | 9 |
| src/main/resources/templates/fragments/selectField.html | Reusable UI Components | 5 |
| src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | Pet Owner Management | 17 |
| src/main/java/org/springframework/samples/petclinic/owner/PetController.java | Pet Management | 18 |
| src/main/resources/templates/owners/createOrUpdateOwnerForm.html | Pet Owner Management | 4 |
| src/main/resources/templates/owners/findOwners.html | Pet Owner Management | 6 |
| src/main/resources/templates/owners/ownerDetails.html | Pet Owner Management | 8 |
| src/main/resources/templates/owners/ownersList.html | Pet Owner Management | 4 |
| src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | Vet Appointments | 10 |
| src/main/java/org/springframework/samples/petclinic/vet/Specialty.java | Veterinarian Directory | 3 |
| src/main/resources/templates/pets/createOrUpdatePetForm.html | Pet Management | 6 |
| src/main/resources/templates/pets/createOrUpdateVisitForm.html | Vet Appointments | 7 |
| src/main/java/org/springframework/samples/petclinic/vet/Vet.java | Veterinarian Directory | 8 |
| src/main/java/org/springframework/samples/petclinic/vet/Vets.java | Veterinarian Directory | 5 |
| src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | Veterinarian Directory | 5 |
| src/main/java/org/springframework/samples/petclinic/vet/VetController.java | Veterinarian Directory | 9 |
| src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | Application Startup | 4 |
| src/main/resources/templates/vets/vetList.html | Veterinarian Directory | 4 |
| src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java | Application Startup | 4 |
| src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java | Data Caching | 5 |
| src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | Language Support | 5 |
| src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java | Reusable UI Components | 4 |
| src/main/java/org/springframework/samples/petclinic/system/CrashController.java | Error Handling | 4 |
| src/main/resources/templates/error.html | Error Handling | 2 |
| src/main/resources/templates/welcome.html | Reusable UI Components | 3 |
| docker-compose.yml | Application Settings | 1 |
| src/main/java/org/springframework/samples/petclinic/model/package-info.java | Base Data Models | 1 |
| src/main/java/org/springframework/samples/petclinic/owner/package-info.java | Pet Owner Management | 1 |
| src/main/java/org/springframework/samples/petclinic/package-info.java | Application Startup | 1 |
| src/main/java/org/springframework/samples/petclinic/system/package-info.java | Application Settings | 1 |
| src/main/java/org/springframework/samples/petclinic/vet/package-info.java | Veterinarian Directory | 1 |
| src/main/resources/application-mysql.properties | Application Settings | 1 |
| src/main/resources/application-postgres.properties | Application Settings | 1 |
| src/main/resources/application.properties | Application Settings | 7 |
| src/main/resources/messages/messages.properties | Language Support | 1 |
| src/main/scss/header.scss | Website Styling | 8 |
| src/main/scss/petclinic.scss | Website Styling | 26 |
| src/main/scss/responsive.scss | Website Styling | 7 |
| src/main/scss/typography.scss | Website Styling | 8 |
| src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java | Input Validation | 7 |
| src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java | Integration Testing | 8 |
| src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java | Integration Testing | 5 |
| src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | Pet Owner Management | 26 |
| src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java | Pet Management | 5 |
| src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | Pet Management | 25 |
| src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java | Pet Categories | 10 |
| src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | Input Validation | 19 |
| src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | Vet Appointments | 13 |
| src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java | Integration Testing | 6 |
| src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | Integration Testing | 11 |
| src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | Integration Testing | 16 |
| src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | Integration Testing | 19 |
| src/test/java/org/springframework/samples/petclinic/service/EntityUtils.java | Integration Testing | 4 |
| src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java | Error Handling | 8 |
| src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java | Error Handling | 5 |
| src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java | Language Support | 11 |
| src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java | Reusable UI Components | 5 |
| src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | Veterinarian Directory | 11 |
| src/test/java/org/springframework/samples/petclinic/vet/VetTests.java | Veterinarian Directory | 4 |

## Verification

- All 18 domains populated; 641 unique coordinate IDs, 81 physical files, 722 replay events, 12 mixed-domain files.
- All 1,444 forward and reverse transitions passed simulated DOM tests. Scoped map membership checked for all 18 domains; mixed-file selection switches scope correctly; older saved scope labels migrate using the selected block.
- Existing replay plan, exact source text, dependency ordering, technical-layer colors, and nanoGPT application unchanged. Connection navigation/restore, inline copy, and Close all tabs also passed regression checks.
- Domain choices are reviewed educational classifications; multi-purpose blocks have a predominant domain rather than duplicate coordinates. Live-browser visual verification remains outstanding.

## v42 presentation parity

All 18 domain descriptions and 641 coordinate labels use plain-language explanations, combining source-specific notes and source-pattern summaries. Five architectural sections, default-on Auto-expand, compact mode and yellow empty file-creation markers match GradStudio. The 81 files, 641 coordinates and 722 replay events, IDs, source snapshot, palette, membership and dependency plan are unchanged. Geometry/replay-state checks: 4338 states, 486 creation markers and 486 first-block transitions across three viewport widths and both toggle settings. Real-browser verification remains separate.
