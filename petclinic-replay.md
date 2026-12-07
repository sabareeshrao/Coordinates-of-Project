# PetClinic dependency-informed replay — v38

Pinned source: `1a87d2987d2cb7bd4247859db286b068cad1c40c`.

Preserved 81 indexed files, 641 original coordinate IDs and 722 events. Order is reconstructed for learning, not actual developer chronology or runtime execution. Existing source snapshot is partial. Static Java lexical/type/receiver inference is not compiler-complete; external references, overloaded methods and dynamic Spring/JPA behavior are not exhaustively resolved.

| Metric | Before | After |
|---|---:|---:|
| All 1422 unique reviewed/rule-derived learning constraints out of order | 39 | 0 |
| Existing 188 directed references out of order | 6 | 0 |

Hard package/import containment, enclosing types and procedural source order are preserved. Strongly connected components: 0; any residual exceptions are listed below, not hidden or represented as a runtime graph. These include lexical field/method candidates that can be shadowed. Static references are separate from the plan; no extra arrows are fabricated by learning constraints.

## Constraints by category

- Existing directed reference: 181
- Source-local order: 195
- Type containment: 275
- File structure: 365
- Field context: 189
- Local import: 24
- Local type reference: 132
- Same-type helper: 30
- Schema before seeds: 3
- Template fragment: 13
- Controller view: 15

## Remaining cyclic exceptions

None.

## Complete replay

| Step | Source | Event |
|---:|---|---|
| 1 | pom.xml | Create file |
| 2 | pom.xml:1–9 | <?xml version="1.0" encoding="UTF-8"?> |
| 3 | pom.xml:11–15 | <groupId>org.springframework.samples</groupId> |
| 4 | pom.xml:17–23 | <properties> |
| 5 | pom.xml:25–37 | <!-- Web dependencies --> |
| 6 | pom.xml:39–64 | <dependencies> |
| 7 | pom.xml:66–73 | <dependency> |
| 8 | pom.xml:75–104 | <dependency> |
| 9 | pom.xml:105–111 | </dependency> |
| 10 | pom.xml:113–117 | <dependency> |
| 11 | pom.xml:119–148 | <dependency> |
| 12 | pom.xml:149–178 | </dependencies> |
| 13 | pom.xml:179–208 | <goals> |
| 14 | pom.xml:209–238 | <configuration> |
| 15 | pom.xml:239–268 | <goals> |
| 16 | pom.xml:269–297 | </execution> |
| 17 | pom.xml:299–328 | <profiles> |
| 18 | pom.xml:329–358 | <groupId>com.gitlab.haynes</groupId> |
| 19 | pom.xml:359–388 | <plugins> |
| 20 | pom.xml:389–417 | </goals> |
| 21 | settings.gradle | Create file |
| 22 | settings.gradle:1–1 | rootProject.name = 'spring-petclinic' |
| 23 | build.gradle | Create file |
| 24 | build.gradle:1–11 | plugins { |
| 25 | build.gradle:13–16 | gradle.startParameter.excludedTaskNames += [ "checkFormatAot", |
| 26 | build.gradle:18–22 | java { |
| 27 | build.gradle:24–33 | repositories { |
| 28 | build.gradle:35–60 | dependencies { |
| 29 | build.gradle:62–69 | jacoco { |
| 30 | build.gradle:71–75 | tasks.named('bootJar') { |
| 31 | build.gradle:77–84 | tasks.named('bootBuildImage') { |
| 32 | build.gradle:86–92 | def checkstyleConfigDir = new File(rootDir, 'src/checkstyle') |
| 33 | build.gradle:94–112 | checkstyleNohttp { |
| 34 | build.gradle:114–118 | tasks.named("formatMain").configure { dependsOn("checkstyleMai |
| 35 | build.gradle:120–124 | checkstyleAot.enabled = false |
| 36 | build.gradle:126–127 | formatAot.enabled = false |
| 37 | gradle.properties | Create file |
| 38 | gradle.properties:1–4 | org.gradle.configuration-cache=false |
| 39 | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java | Create file |
| 40 | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java:16–16 | Package declaration |
| 41 | src/main/resources/application-mysql.properties | Create file |
| 42 | src/main/resources/application-mysql.properties:1–7 | database=mysql |
| 43 | src/main/resources/application-postgres.properties | Create file |
| 44 | src/main/resources/application-postgres.properties:1–7 | database=postgres |
| 45 | src/main/resources/application.properties | Create file |
| 46 | src/main/resources/application.properties:1–4 | database=h2 |
| 47 | src/main/resources/application.properties:6–7 | spring.thymeleaf.mode=HTML |
| 48 | src/main/resources/application.properties:9–13 | spring.jpa.hibernate.ddl-auto=none |
| 49 | src/main/resources/application.properties:15–16 | spring.messages.basename=messages/messages |
| 50 | src/main/resources/application.properties:18–21 | management.endpoints.web.exposure.include=* |
| 51 | src/main/resources/application.properties:23–26 | logging.level.org.springframework=INFO |
| 52 | src/main/resources/application.properties:28–29 | spring.web.resources.cache.cachecontrol.max-age=12h |
| 53 | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java:18–23 | Imports |
| 54 | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java:32–33 | BaseEntity |
| 55 | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java:35–37 | id |
| 56 | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java:39–41 | getId() |
| 57 | docker-compose.yml | Create file |
| 58 | docker-compose.yml:1–21 | services: |
| 59 | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java:43–45 | setId() |
| 60 | src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java:47–49 | isNew() |
| 61 | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java | Create file |
| 62 | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java:16–16 | Package declaration |
| 63 | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java | Create file |
| 64 | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java:17–17 | Package declaration |
| 65 | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java:19–21 | Imports |
| 66 | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java:18–20 | Imports |
| 67 | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java:30–31 | NamedEntity |
| 68 | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java:33–35 | name |
| 69 | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java:37–39 | getName() |
| 70 | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java:41–43 | setName() |
| 71 | src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java:45–49 | toString() |
| 72 | src/main/java/org/springframework/samples/petclinic/model/Person.java | Create file |
| 73 | src/main/java/org/springframework/samples/petclinic/model/Person.java:16–16 | Package declaration |
| 74 | src/main/java/org/springframework/samples/petclinic/model/Person.java:18–21 | Imports |
| 75 | src/main/java/org/springframework/samples/petclinic/model/Person.java:28–29 | Person |
| 76 | src/main/java/org/springframework/samples/petclinic/model/Person.java:31–34 | firstName |
| 77 | src/main/java/org/springframework/samples/petclinic/model/Person.java:36–39 | lastName |
| 78 | src/main/java/org/springframework/samples/petclinic/model/Person.java:41–43 | getFirstName() |
| 79 | src/main/java/org/springframework/samples/petclinic/model/Person.java:45–47 | setFirstName() |
| 80 | src/main/java/org/springframework/samples/petclinic/model/Person.java:49–51 | getLastName() |
| 81 | src/main/java/org/springframework/samples/petclinic/model/Person.java:53–55 | setLastName() |
| 82 | src/main/resources/db/h2/schema.sql | Create file |
| 83 | src/main/resources/db/h2/schema.sql:1–1 | DROP TABLE vet_specialties |
| 84 | src/main/resources/db/h2/schema.sql:2–2 | DROP TABLE vets |
| 85 | src/main/resources/db/h2/schema.sql:3–3 | DROP TABLE specialties |
| 86 | src/main/resources/db/h2/schema.sql:4–4 | DROP TABLE visits |
| 87 | src/main/resources/db/h2/schema.sql:5–5 | DROP TABLE pets |
| 88 | src/main/resources/db/h2/schema.sql:6–6 | DROP TABLE types |
| 89 | src/main/resources/db/h2/schema.sql:7–7 | DROP TABLE owners |
| 90 | src/main/resources/db/h2/schema.sql:10–14 | CREATE TABLE vets |
| 91 | src/main/resources/db/h2/schema.sql:15–15 | CREATE INDEX vets_last_name |
| 92 | src/main/resources/db/h2/schema.sql:17–20 | CREATE TABLE specialties |
| 93 | src/main/resources/db/h2/schema.sql:21–21 | CREATE INDEX specialties_name |
| 94 | src/main/resources/db/h2/schema.sql:23–26 | CREATE TABLE vet_specialties |
| 95 | src/main/resources/db/h2/schema.sql:27–27 | ALTER TABLE vet_specialties |
| 96 | src/main/resources/db/h2/schema.sql:28–28 | ALTER TABLE vet_specialties |
| 97 | src/main/resources/db/h2/schema.sql:30–33 | CREATE TABLE types |
| 98 | src/main/resources/db/h2/schema.sql:34–34 | CREATE INDEX types_name |
| 99 | src/main/resources/db/h2/schema.sql:36–43 | CREATE TABLE owners |
| 100 | src/main/resources/db/h2/schema.sql:44–44 | CREATE INDEX owners_last_name |
| 101 | src/main/resources/db/h2/schema.sql:46–52 | CREATE TABLE pets |
| 102 | src/main/resources/db/h2/schema.sql:53–53 | ALTER TABLE pets |
| 103 | src/main/resources/db/h2/schema.sql:54–54 | ALTER TABLE pets |
| 104 | src/main/resources/db/h2/schema.sql:55–55 | ALTER TABLE pets |
| 105 | src/main/resources/db/h2/schema.sql:56–56 | CREATE INDEX pets_name |
| 106 | src/main/resources/db/h2/schema.sql:58–63 | CREATE TABLE visits |
| 107 | src/main/resources/db/h2/schema.sql:64–64 | ALTER TABLE visits |
| 108 | src/main/resources/db/h2/schema.sql:65–65 | CREATE INDEX visits_pet_id |
| 109 | src/main/resources/db/mysql/schema.sql | Create file |
| 110 | src/main/resources/db/mysql/schema.sql:1–6 | CREATE TABLE IF |
| 111 | src/main/resources/db/mysql/schema.sql:8–12 | CREATE TABLE IF |
| 112 | src/main/resources/db/mysql/schema.sql:14–20 | CREATE TABLE IF |
| 113 | src/main/resources/db/mysql/schema.sql:22–26 | CREATE TABLE IF |
| 114 | src/main/resources/db/mysql/schema.sql:28–36 | CREATE TABLE IF |
| 115 | src/main/resources/db/mysql/schema.sql:38–48 | CREATE TABLE IF |
| 116 | src/main/resources/db/mysql/schema.sql:50–56 | CREATE TABLE IF |
| 117 | src/main/resources/db/postgres/schema.sql | Create file |
| 118 | src/main/resources/db/postgres/schema.sql:1–5 | CREATE TABLE IF |
| 119 | src/main/resources/db/postgres/schema.sql:6–6 | CREATE INDEX IF |
| 120 | src/main/resources/db/postgres/schema.sql:8–11 | CREATE TABLE IF |
| 121 | src/main/resources/db/postgres/schema.sql:12–12 | CREATE INDEX IF |
| 122 | src/main/resources/db/postgres/schema.sql:14–18 | CREATE TABLE IF |
| 123 | src/main/resources/db/postgres/schema.sql:20–23 | CREATE TABLE IF |
| 124 | src/main/resources/db/postgres/schema.sql:24–24 | CREATE INDEX IF |
| 125 | src/main/resources/db/postgres/schema.sql:26–33 | CREATE TABLE IF |
| 126 | src/main/resources/db/postgres/schema.sql:34–34 | CREATE INDEX IF |
| 127 | src/main/resources/db/postgres/schema.sql:36–42 | CREATE TABLE IF |
| 128 | src/main/resources/db/postgres/schema.sql:43–43 | CREATE INDEX IF |
| 129 | src/main/resources/db/postgres/schema.sql:44–44 | CREATE INDEX IF |
| 130 | src/main/resources/db/postgres/schema.sql:45–45 | SQL statement |
| 131 | src/main/resources/db/postgres/schema.sql:47–52 | CREATE TABLE IF |
| 132 | src/main/resources/db/postgres/schema.sql:53–53 | CREATE INDEX IF |
| 133 | src/main/java/org/springframework/samples/petclinic/owner/PetType.java | Create file |
| 134 | src/main/java/org/springframework/samples/petclinic/owner/PetType.java:16–16 | Package declaration |
| 135 | src/main/java/org/springframework/samples/petclinic/owner/PetType.java:18–21 | Imports |
| 136 | src/main/java/org/springframework/samples/petclinic/owner/PetType.java:26–28 | PetType |
| 137 | src/main/resources/db/h2/data.sql | Create file |
| 138 | src/main/resources/db/h2/data.sql:1–6 | INSERT INTO vets |
| 139 | src/main/resources/db/h2/data.sql:8–10 | INSERT INTO specialties |
| 140 | src/main/resources/db/h2/data.sql:12–16 | INSERT INTO vet_specialties |
| 141 | src/main/resources/db/h2/data.sql:18–23 | INSERT INTO types |
| 142 | src/main/resources/db/h2/data.sql:25–34 | INSERT INTO owners |
| 143 | src/main/resources/db/h2/data.sql:36–48 | INSERT INTO pets |
| 144 | src/main/resources/db/h2/data.sql:50–53 | INSERT INTO visits |
| 145 | src/main/resources/db/mysql/data.sql | Create file |
| 146 | src/main/resources/db/mysql/data.sql:1–6 | INSERT IGNORE INTO vets |
| 147 | src/main/resources/db/mysql/data.sql:8–10 | INSERT IGNORE INTO specialties |
| 148 | src/main/resources/db/mysql/data.sql:12–16 | INSERT IGNORE INTO vet_specialties |
| 149 | src/main/resources/db/mysql/data.sql:18–23 | INSERT IGNORE INTO types |
| 150 | src/main/resources/db/mysql/data.sql:25–34 | INSERT IGNORE INTO owners |
| 151 | src/main/resources/db/mysql/data.sql:36–48 | INSERT IGNORE INTO pets |
| 152 | src/main/resources/db/mysql/data.sql:50–53 | INSERT IGNORE INTO visits |
| 153 | src/main/resources/db/postgres/data.sql | Create file |
| 154 | src/main/resources/db/postgres/data.sql:1–6 | INSERT INTO vets |
| 155 | src/main/resources/db/postgres/data.sql:8–10 | INSERT INTO specialties |
| 156 | src/main/resources/db/postgres/data.sql:12–16 | INSERT INTO vet_specialties |
| 157 | src/main/resources/db/postgres/data.sql:18–23 | INSERT INTO types |
| 158 | src/main/resources/db/postgres/data.sql:25–34 | INSERT INTO owners |
| 159 | src/main/resources/db/postgres/data.sql:36–48 | INSERT INTO pets |
| 160 | src/main/resources/db/postgres/data.sql:50–53 | INSERT INTO visits |
| 161 | src/main/java/org/springframework/samples/petclinic/owner/Visit.java | Create file |
| 162 | src/main/java/org/springframework/samples/petclinic/owner/Visit.java:16–16 | Package declaration |
| 163 | src/main/java/org/springframework/samples/petclinic/owner/Visit.java:18–27 | Imports |
| 164 | src/main/java/org/springframework/samples/petclinic/owner/Visit.java:35–37 | Visit |
| 165 | src/main/java/org/springframework/samples/petclinic/owner/Visit.java:39–41 | date |
| 166 | src/main/java/org/springframework/samples/petclinic/owner/Visit.java:43–45 | description |
| 167 | src/main/java/org/springframework/samples/petclinic/owner/Visit.java:50–52 | Visit() |
| 168 | src/main/java/org/springframework/samples/petclinic/owner/Visit.java:54–56 | getDate() |
| 169 | src/main/java/org/springframework/samples/petclinic/owner/Visit.java:58–60 | setDate() |
| 170 | src/main/java/org/springframework/samples/petclinic/owner/Visit.java:62–64 | getDescription() |
| 171 | src/main/java/org/springframework/samples/petclinic/owner/Visit.java:66–68 | setDescription() |
| 172 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java | Create file |
| 173 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:16–16 | Package declaration |
| 174 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:18–34 | Imports |
| 175 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:44–46 | Pet |
| 176 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:48–50 | birthDate |
| 177 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:52–54 | type |
| 178 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:56–59 | visits |
| 179 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:61–63 | setBirthDate() |
| 180 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:65–67 | getBirthDate() |
| 181 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:69–71 | getType() |
| 182 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:73–75 | setType() |
| 183 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:77–79 | getVisits() |
| 184 | src/main/java/org/springframework/samples/petclinic/owner/Pet.java:81–83 | addVisit() |
| 185 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java | Create file |
| 186 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:16–16 | Package declaration |
| 187 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:18–36 | Imports |
| 188 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:48–50 | Owner |
| 189 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:52–55 | address |
| 190 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:57–60 | city |
| 191 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:62–65 | telephone |
| 192 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:67–70 | pets |
| 193 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:72–74 | getAddress() |
| 194 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:76–78 | setAddress() |
| 195 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:80–82 | getCity() |
| 196 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:84–86 | setCity() |
| 197 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:88–90 | getTelephone() |
| 198 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:92–94 | setTelephone() |
| 199 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:96–98 | getPets() |
| 200 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:100–113 | addPet() |
| 201 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:120–122 | getPet() |
| 202 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:129–139 | getPet() |
| 203 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:147–157 | getPet() |
| 204 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:159–169 | toString() |
| 205 | src/main/java/org/springframework/samples/petclinic/owner/Owner.java:176–186 | addVisit() |
| 206 | src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java | Create file |
| 207 | src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java:16–16 | Package declaration |
| 208 | src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java:18–22 | Imports |
| 209 | src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java:36–36 | OwnerRepository |
| 210 | src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java:45–45 | findByLastNameStartingWith() |
| 211 | src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java:60–60 | findById() |
| 212 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java | Create file |
| 213 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java:17–17 | Package declaration |
| 214 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java:19–22 | Imports |
| 215 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java:30–30 | PetTypeRepository |
| 216 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java:36–37 | findPetTypes() |
| 217 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java | Create file |
| 218 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java:16–16 | Package declaration |
| 219 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java:18–24 | Imports |
| 220 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java:36–37 | PetTypeFormatter |
| 221 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java:39–39 | types |
| 222 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java:41–43 | PetTypeFormatter() |
| 223 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java:45–49 | print() |
| 224 | src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java:51–60 | parse() |
| 225 | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java | Create file |
| 226 | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java:16–16 | Package declaration |
| 227 | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java:18–20 | Imports |
| 228 | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java:32–32 | PetValidator |
| 229 | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java:34–34 | REQUIRED |
| 230 | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java:36–36 | MAX_NAME_LENGTH |
| 231 | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java:38–59 | validate() |
| 232 | src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java:64–67 | supports() |
| 233 | src/main/resources/templates/fragments/inputField.html | Create file |
| 234 | src/main/resources/templates/fragments/inputField.html:1–3 | <!DOCTYPE html> |
| 235 | src/main/resources/templates/fragments/inputField.html:5–7 | <body> |
| 236 | src/main/resources/templates/fragments/inputField.html:8–10 | <div th:with="valid=${!#fields.hasErrors(name)}" th:class="${'for |
| 237 | src/main/resources/templates/fragments/inputField.html:11–16 | <div class="col-sm-10"> |
| 238 | src/main/resources/templates/fragments/inputField.html:17–27 | <th:block th:if="${!valid}"> |
| 239 | src/main/resources/templates/fragments/layout.html | Create file |
| 240 | src/main/resources/templates/fragments/layout.html:1–3 | <!DOCTYPE html> |
| 241 | src/main/resources/templates/fragments/layout.html:5–16 | <head> |
| 242 | src/main/resources/templates/fragments/layout.html:18–20 | <body> |
| 243 | src/main/resources/templates/fragments/layout.html:21–25 | <div class="container-fluid"> |
| 244 | src/main/resources/templates/fragments/layout.html:26–65 | <div class="collapse navbar-collapse" id="main-navbar" style> |
| 245 | src/main/resources/templates/fragments/layout.html:66–67 | <div class="container-fluid"> |
| 246 | src/main/resources/templates/fragments/layout.html:69–72 | <th:block th:insert="${template}" /> |
| 247 | src/main/resources/templates/fragments/layout.html:73–82 | <div class="container"> |
| 248 | src/main/resources/templates/fragments/layout.html:84–88 | <script th:src="@{/webjars/bootstrap/dist/js/bootstrap.bundle.min |
| 249 | src/main/resources/templates/fragments/selectField.html | Create file |
| 250 | src/main/resources/templates/fragments/selectField.html:1–3 | <!DOCTYPE html> |
| 251 | src/main/resources/templates/fragments/selectField.html:5–7 | <body> |
| 252 | src/main/resources/templates/fragments/selectField.html:8–10 | <div th:with="valid=${!#fields.hasErrors(name)}" th:class="${'for |
| 253 | src/main/resources/templates/fragments/selectField.html:12–16 | <div class="col-sm-10"> |
| 254 | src/main/resources/templates/fragments/selectField.html:17–27 | <th:block th:if="${!valid}"> |
| 255 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java | Create file |
| 256 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:16–16 | Package declaration |
| 257 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:18–39 | Imports |
| 258 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:48–49 | OwnerController |
| 259 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:51–51 | VIEWS_OWNER_CREATE_OR_UPDATE_FORM |
| 260 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:53–53 | owners |
| 261 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:55–57 | OwnerController() |
| 262 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:59–62 | setAllowedFields() |
| 263 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:64–70 | findOwner() |
| 264 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:141–146 | findPaginatedForOwnersLastName() |
| 265 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:178–186 | showOwner() |
| 266 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java | Create file |
| 267 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:16–16 | Package declaration |
| 268 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:18–39 | Imports |
| 269 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:47–49 | PetController |
| 270 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:51–51 | VIEWS_PETS_CREATE_OR_UPDATE_FORM |
| 271 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:53–53 | owners |
| 272 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:55–55 | types |
| 273 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:57–60 | PetController() |
| 274 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:62–65 | populatePetTypes() |
| 275 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:67–73 | findOwner() |
| 276 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:75–87 | findPet() |
| 277 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:89–92 | initOwnerBinder() |
| 278 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:94–98 | initPetBinder() |
| 279 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:186–200 | updatePetDetails() |
| 280 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:202–205 | isDuplicatePetNameViolation() |
| 281 | src/main/resources/templates/owners/createOrUpdateOwnerForm.html | Create file |
| 282 | src/main/resources/templates/owners/createOrUpdateOwnerForm.html:1–3 | <!DOCTYPE html> |
| 283 | src/main/resources/templates/owners/createOrUpdateOwnerForm.html:5–7 | <body> |
| 284 | src/main/resources/templates/owners/createOrUpdateOwnerForm.html:8–15 | <form th:object="${owner}" class="form-horizontal" id="add-owner- |
| 285 | src/main/resources/templates/owners/createOrUpdateOwnerForm.html:16–25 | <div class="form-group"> |
| 286 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:72–75 | initCreationForm() |
| 287 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:77–87 | processCreationForm() |
| 288 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:148–151 | initUpdateOwnerForm() |
| 289 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:153–171 | processUpdateOwnerForm() |
| 290 | src/main/resources/templates/owners/findOwners.html | Create file |
| 291 | src/main/resources/templates/owners/findOwners.html:1–3 | <!DOCTYPE html> |
| 292 | src/main/resources/templates/owners/findOwners.html:5–7 | <body> |
| 293 | src/main/resources/templates/owners/findOwners.html:9–12 | <form th:object="${owner}" th:action="@{/owners}" method="get" cl |
| 294 | src/main/resources/templates/owners/findOwners.html:13–15 | <div class="col-sm-10"> |
| 295 | src/main/resources/templates/owners/findOwners.html:16–22 | <div th:if="${#fields.hasAnyErrors()}"> |
| 296 | src/main/resources/templates/owners/findOwners.html:23–35 | <div class="form-group"> |
| 297 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:89–92 | initFindForm() |
| 298 | src/main/resources/templates/owners/ownerDetails.html | Create file |
| 299 | src/main/resources/templates/owners/ownerDetails.html:1–3 | <!DOCTYPE html> |
| 300 | src/main/resources/templates/owners/ownerDetails.html:5–7 | <body> |
| 301 | src/main/resources/templates/owners/ownerDetails.html:9–11 | <div th:if="${message}" class="alert alert-success" id="success-m |
| 302 | src/main/resources/templates/owners/ownerDetails.html:13–15 | <div th:if="${error}" class="alert alert-danger" id="error-messag |
| 303 | src/main/resources/templates/owners/ownerDetails.html:17–44 | <table class="table table-striped" th:object="${owner}"> |
| 304 | src/main/resources/templates/owners/ownerDetails.html:46–59 | <table class="table table-striped"> |
| 305 | src/main/resources/templates/owners/ownerDetails.html:60–79 | <table class="table-condensed"> |
| 306 | src/main/resources/templates/owners/ownerDetails.html:80–96 | <script> |
| 307 | src/main/resources/templates/owners/ownersList.html | Create file |
| 308 | src/main/resources/templates/owners/ownersList.html:1–3 | <!DOCTYPE html> |
| 309 | src/main/resources/templates/owners/ownersList.html:5–7 | <body> |
| 310 | src/main/resources/templates/owners/ownersList.html:9–30 | <table id="owners" class="table table-striped"> |
| 311 | src/main/resources/templates/owners/ownersList.html:31–61 | <div th:if="${totalPages > 1}"> |
| 312 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:132–139 | addPaginationModel() |
| 313 | src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java:94–130 | processFindForm() |
| 314 | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java | Create file |
| 315 | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java:16–16 | Package declaration |
| 316 | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java:18–32 | Imports |
| 317 | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java:42–43 | VisitController |
| 318 | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java:45–45 | owners |
| 319 | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java:47–49 | VisitController() |
| 320 | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java:51–54 | setAllowedFields() |
| 321 | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java:63–81 | loadPetWithVisit() |
| 322 | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java:83–86 | minVisitDate() |
| 323 | src/main/java/org/springframework/samples/petclinic/vet/Specialty.java | Create file |
| 324 | src/main/java/org/springframework/samples/petclinic/vet/Specialty.java:16–16 | Package declaration |
| 325 | src/main/java/org/springframework/samples/petclinic/vet/Specialty.java:18–21 | Imports |
| 326 | src/main/java/org/springframework/samples/petclinic/vet/Specialty.java:28–30 | Specialty |
| 327 | src/main/resources/templates/pets/createOrUpdatePetForm.html | Create file |
| 328 | src/main/resources/templates/pets/createOrUpdatePetForm.html:1–3 | <!DOCTYPE html> |
| 329 | src/main/resources/templates/pets/createOrUpdatePetForm.html:5–7 | <body> |
| 330 | src/main/resources/templates/pets/createOrUpdatePetForm.html:8–10 | <th:block th:if="${pet['new']}" th:text="#{new}">New </th:block> |
| 331 | src/main/resources/templates/pets/createOrUpdatePetForm.html:11–13 | <form th:object="${pet}" class="form-horizontal" method="post"> |
| 332 | src/main/resources/templates/pets/createOrUpdatePetForm.html:14–23 | <div class="form-group"> |
| 333 | src/main/resources/templates/pets/createOrUpdatePetForm.html:24–34 | <div class="form-group"> |
| 334 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:100–105 | initCreationForm() |
| 335 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:107–137 | processCreationForm() |
| 336 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:139–142 | initUpdateForm() |
| 337 | src/main/java/org/springframework/samples/petclinic/owner/PetController.java:144–179 | processUpdateForm() |
| 338 | src/main/resources/templates/pets/createOrUpdateVisitForm.html | Create file |
| 339 | src/main/resources/templates/pets/createOrUpdateVisitForm.html:1–3 | <!DOCTYPE html> |
| 340 | src/main/resources/templates/pets/createOrUpdateVisitForm.html:5–7 | <body> |
| 341 | src/main/resources/templates/pets/createOrUpdateVisitForm.html:8–12 | <th:block th:if="${visit['new']}" th:text="#{new}">New </th:block |
| 342 | src/main/resources/templates/pets/createOrUpdateVisitForm.html:13–28 | <table class="table table-striped"> |
| 343 | src/main/resources/templates/pets/createOrUpdateVisitForm.html:30–34 | <form th:object="${visit}" class="form-horizontal" method="post"> |
| 344 | src/main/resources/templates/pets/createOrUpdateVisitForm.html:36–45 | <div class="form-group"> |
| 345 | src/main/resources/templates/pets/createOrUpdateVisitForm.html:46–59 | <table class="table table-striped"> |
| 346 | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java:90–93 | initNewVisitForm() |
| 347 | src/main/java/org/springframework/samples/petclinic/owner/VisitController.java:97–112 | processNewVisitForm() |
| 348 | src/main/java/org/springframework/samples/petclinic/vet/Vet.java | Create file |
| 349 | src/main/java/org/springframework/samples/petclinic/vet/Vet.java:16–16 | Package declaration |
| 350 | src/main/java/org/springframework/samples/petclinic/vet/Vet.java:18–33 | Imports |
| 351 | src/main/java/org/springframework/samples/petclinic/vet/Vet.java:43–45 | Vet |
| 352 | src/main/java/org/springframework/samples/petclinic/vet/Vet.java:47–50 | inverseJoinColumns |
| 353 | src/main/java/org/springframework/samples/petclinic/vet/Vet.java:52–57 | getSpecialtiesInternal() |
| 354 | src/main/java/org/springframework/samples/petclinic/vet/Vet.java:59–64 | getSpecialties() |
| 355 | src/main/java/org/springframework/samples/petclinic/vet/Vet.java:66–68 | getNrOfSpecialties() |
| 356 | src/main/java/org/springframework/samples/petclinic/vet/Vet.java:70–72 | addSpecialty() |
| 357 | src/main/java/org/springframework/samples/petclinic/vet/Vets.java | Create file |
| 358 | src/main/java/org/springframework/samples/petclinic/vet/Vets.java:16–16 | Package declaration |
| 359 | src/main/java/org/springframework/samples/petclinic/vet/Vets.java:18–22 | Imports |
| 360 | src/main/java/org/springframework/samples/petclinic/vet/Vets.java:30–31 | Vets |
| 361 | src/main/java/org/springframework/samples/petclinic/vet/Vets.java:33–33 | vets |
| 362 | src/main/java/org/springframework/samples/petclinic/vet/Vets.java:35–41 | getVetList() |
| 363 | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java | Create file |
| 364 | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java:16–16 | Package declaration |
| 365 | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java:18–25 | Imports |
| 366 | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java:38–38 | VetRepository |
| 367 | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java:44–46 | findAll() |
| 368 | src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java:54–56 | findAll() |
| 369 | src/main/java/org/springframework/samples/petclinic/vet/VetController.java | Create file |
| 370 | src/main/java/org/springframework/samples/petclinic/vet/VetController.java:16–16 | Package declaration |
| 371 | src/main/java/org/springframework/samples/petclinic/vet/VetController.java:18–28 | Imports |
| 372 | src/main/java/org/springframework/samples/petclinic/vet/VetController.java:36–37 | VetController |
| 373 | src/main/java/org/springframework/samples/petclinic/vet/VetController.java:39–39 | vetRepository |
| 374 | src/main/java/org/springframework/samples/petclinic/vet/VetController.java:41–43 | VetController() |
| 375 | src/main/java/org/springframework/samples/petclinic/vet/VetController.java:65–70 | findPaginated() |
| 376 | src/main/java/org/springframework/samples/petclinic/vet/VetController.java:72–79 | showResourcesVetList() |
| 377 | src/main/resources/templates/vets/vetList.html | Create file |
| 378 | src/main/resources/templates/vets/vetList.html:1–3 | <!DOCTYPE html> |
| 379 | src/main/resources/templates/vets/vetList.html:5–7 | <body> |
| 380 | src/main/resources/templates/vets/vetList.html:9–25 | <table id="vets" class="table table-striped"> |
| 381 | src/main/resources/templates/vets/vetList.html:26–57 | <div th:if="${totalPages > 1}"> |
| 382 | src/main/java/org/springframework/samples/petclinic/vet/VetController.java:56–63 | addPaginationModel() |
| 383 | src/main/java/org/springframework/samples/petclinic/vet/VetController.java:45–54 | showVetList() |
| 384 | src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java | Create file |
| 385 | src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java:17–17 | Package declaration |
| 386 | src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java:19–31 | Imports |
| 387 | src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java:33–33 | PetClinicRuntimeHints |
| 388 | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java:28–30 | PetClinicApplication |
| 389 | src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java:32–34 | main() |
| 390 | src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java:35–53 | registerHints() |
| 391 | src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java | Create file |
| 392 | src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java:17–17 | Package declaration |
| 393 | src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java:19–24 | Imports |
| 394 | src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java:31–33 | CacheConfiguration |
| 395 | src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java:49–51 | cacheConfiguration() |
| 396 | src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java:35–38 | petclinicCacheConfigurationCustomizer() |
| 397 | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java | Create file |
| 398 | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java:17–17 | Package declaration |
| 399 | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java:19–27 | Imports |
| 400 | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java:39–40 | WebConfiguration |
| 401 | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java:47–52 | localeResolver() |
| 402 | src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java:58–63 | addInterceptors() |
| 403 | src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java | Create file |
| 404 | src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java:17–17 | Package declaration |
| 405 | src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java:19–20 | Imports |
| 406 | src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java:22–23 | WelcomeController |
| 407 | src/main/java/org/springframework/samples/petclinic/system/CrashController.java | Create file |
| 408 | src/main/java/org/springframework/samples/petclinic/system/CrashController.java:16–16 | Package declaration |
| 409 | src/main/java/org/springframework/samples/petclinic/system/CrashController.java:18–19 | Imports |
| 410 | src/main/java/org/springframework/samples/petclinic/system/CrashController.java:28–29 | CrashController |
| 411 | src/main/java/org/springframework/samples/petclinic/system/CrashController.java:31–35 | triggerException() |
| 412 | src/main/resources/templates/error.html | Create file |
| 413 | src/main/resources/templates/error.html:1–3 | <!DOCTYPE html> |
| 414 | src/main/resources/templates/error.html:5–21 | <body> |
| 415 | src/main/resources/templates/welcome.html | Create file |
| 416 | src/main/resources/templates/welcome.html:1–3 | <!DOCTYPE html> |
| 417 | src/main/resources/templates/welcome.html:5–7 | <body> |
| 418 | src/main/resources/templates/welcome.html:8–16 | <div class="row"> |
| 419 | src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java:25–28 | welcome() |
| 420 | src/main/java/org/springframework/samples/petclinic/model/package-info.java | Create file |
| 421 | src/main/java/org/springframework/samples/petclinic/model/package-info.java:20–20 | Package declaration |
| 422 | src/main/java/org/springframework/samples/petclinic/owner/package-info.java | Create file |
| 423 | src/main/java/org/springframework/samples/petclinic/owner/package-info.java:16–16 | Package declaration |
| 424 | src/main/java/org/springframework/samples/petclinic/package-info.java | Create file |
| 425 | src/main/java/org/springframework/samples/petclinic/package-info.java:16–16 | Package declaration |
| 426 | src/main/java/org/springframework/samples/petclinic/system/package-info.java | Create file |
| 427 | src/main/java/org/springframework/samples/petclinic/system/package-info.java:16–16 | Package declaration |
| 428 | src/main/java/org/springframework/samples/petclinic/vet/package-info.java | Create file |
| 429 | src/main/java/org/springframework/samples/petclinic/vet/package-info.java:16–16 | Package declaration |
| 430 | src/main/resources/messages/messages.properties | Create file |
| 431 | src/main/resources/messages/messages.properties:1–52 | welcome=Welcome |
| 432 | src/main/scss/header.scss | Create file |
| 433 | src/main/scss/header.scss:1–8 | .navbar { |
| 434 | src/main/scss/header.scss:10–18 | .navbar a.navbar-brand { |
| 435 | src/main/scss/header.scss:20–29 | .navbar a.navbar-brand span { |
| 436 | src/main/scss/header.scss:31–38 | .navbar a:hover.navbar-brand span { |
| 437 | src/main/scss/header.scss:40–47 | /* line-height: 14px; */ |
| 438 | src/main/scss/header.scss:49–60 | .navbar li > a { |
| 439 | src/main/scss/header.scss:62–71 | .navbar-toggle { |
| 440 | src/main/scss/header.scss:73–73 | } |
| 441 | src/main/scss/petclinic.scss | Create file |
| 442 | src/main/scss/petclinic.scss:1–14 | /* |
| 443 | src/main/scss/petclinic.scss:16–22 | $icon-font-path:    "../../webjars/bootstrap/fonts/"; |
| 444 | src/main/scss/petclinic.scss:24–27 | $body-bg:                           $spring-light-grey; |
| 445 | src/main/scss/petclinic.scss:29–35 | $navbar-default-link-color:         $spring-light-grey; |
| 446 | src/main/scss/petclinic.scss:37–44 | $border-radius-base:             0; |
| 447 | src/main/scss/petclinic.scss:46–53 | $pagination-active-bg:                    $spring-brown; |
| 448 | src/main/scss/petclinic.scss:55–58 | .table-filter { |
| 449 | src/main/scss/petclinic.scss:60–74 | .nav > li > a { |
| 450 | src/main/scss/petclinic.scss:76–84 | &:hover, |
| 451 | src/main/scss/petclinic.scss:87–89 | .container .text-muted { |
| 452 | src/main/scss/petclinic.scss:91–100 | code { |
| 453 | src/main/scss/petclinic.scss:102–110 | h1 { |
| 454 | src/main/scss/petclinic.scss:112–120 | .form-horizontal button.btn-inverse { |
| 455 | src/main/scss/petclinic.scss:122–127 | [ng-cloak].splash { |
| 456 | src/main/scss/petclinic.scss:129–133 | .splash { |
| 457 | src/main/scss/petclinic.scss:135–138 | .error-page { |
| 458 | src/main/scss/petclinic.scss:140–144 | .error-page .error-title { |
| 459 | src/main/scss/petclinic.scss:146–152 | table td { |
| 460 | src/main/scss/petclinic.scss:154–160 | table td.action-column { |
| 461 | src/main/scss/petclinic.scss:162–168 | .xd-containers { |
| 462 | src/main/scss/petclinic.scss:170–176 | .cluster-view .label, .cluster-view .column-block { |
| 463 | src/main/scss/petclinic.scss:178–185 | .cluster-view { |
| 464 | src/main/scss/petclinic.scss:187–193 | .status-help-content-table td { |
| 465 | src/main/scss/petclinic.scss:195–199 | .myspinner { |
| 466 | src/main/scss/petclinic.scss:201–206 | -webkit-transform-origin: 49% 50%; |
| 467 | src/main/scss/petclinic.scss:208–214 | hr { |
| 468 | src/main/scss/responsive.scss | Create file |
| 469 | src/main/scss/responsive.scss:1–7 | @media (max-width: 768px) { |
| 470 | src/main/scss/responsive.scss:9–16 | .navbar a.navbar-brand { |
| 471 | src/main/scss/responsive.scss:18–21 | .homepage-billboard .homepage-subtitle { |
| 472 | src/main/scss/responsive.scss:23–29 | .navbar a.navbar-brand span { |
| 473 | src/main/scss/responsive.scss:31–34 | .xd-container { |
| 474 | src/main/scss/responsive.scss:36–39 | .index-page--subtitle { |
| 475 | src/main/scss/responsive.scss:41–41 | } |
| 476 | src/main/scss/typography.scss | Create file |
| 477 | src/main/scss/typography.scss:1–11 | @font-face { |
| 478 | src/main/scss/typography.scss:13–22 | @font-face { |
| 479 | src/main/scss/typography.scss:24–29 | body, h1, h2, h3, p, input { |
| 480 | src/main/scss/typography.scss:31–35 | h1 { |
| 481 | src/main/scss/typography.scss:37–43 | h2 { |
| 482 | src/main/scss/typography.scss:45–50 | h3 { |
| 483 | src/main/scss/typography.scss:52–55 | p { |
| 484 | src/main/scss/typography.scss:57–60 | strong { |
| 485 | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java | Create file |
| 486 | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java:17–17 | Package declaration |
| 487 | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java:19–29 | Imports |
| 488 | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java:35–35 | ValidatorTests |
| 489 | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java:37–41 | createValidator() |
| 490 | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java:43–46 | getOnlyViolation() |
| 491 | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java:48–62 | shouldNotValidateWhenFirstNameEmpty() |
| 492 | src/test/java/org/springframework/samples/petclinic/model/ValidatorTests.java:64–78 | shouldNotValidateWhenLastNameEmpty() |
| 493 | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java | Create file |
| 494 | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java:17–17 | Package declaration |
| 495 | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java:19–37 | Imports |
| 496 | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java:39–44 | MySqlIntegrationTests |
| 497 | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java:46–48 | container |
| 498 | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java:50–51 | port |
| 499 | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java:53–54 | vets |
| 500 | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java:56–60 | findAll() |
| 501 | src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java:62–67 | ownerDetails() |
| 502 | src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java | Create file |
| 503 | src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java:17–17 | Package declaration |
| 504 | src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java:19–25 | Imports |
| 505 | src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java:32–33 | MysqlTestApplication |
| 506 | src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java:35–40 | container() |
| 507 | src/test/java/org/springframework/samples/petclinic/MysqlTestApplication.java:42–45 | main() |
| 508 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java | Create file |
| 509 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:17–17 | Package declaration |
| 510 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:19–52 | Imports |
| 511 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:60–63 | OwnerControllerTests |
| 512 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:65–65 | TEST_OWNER_ID |
| 513 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:67–68 | mockMvc |
| 514 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:70–71 | owners |
| 515 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:73–90 | george() |
| 516 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:92–104 | setup() |
| 517 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:106–112 | initCreationForm() |
| 518 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:114–123 | processCreationFormSuccess() |
| 519 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:125–134 | processCreationFormHasErrors() |
| 520 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:136–149 | processCreationFormRejectsCityLongerThanColumn() |
| 521 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:151–164 | processCreationFormRejectsAddressLongerThanColumn() |
| 522 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:166–172 | initFindForm() |
| 523 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:174–179 | processFindFormSuccess() |
| 524 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:181–188 | processFindFormRedirectsOutOfBoundsPageToFirstPage() |
| 525 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:190–197 | processFindFormByLastName() |
| 526 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:199–211 | processFindFormIgnoresSurroundingWhitespace() |
| 527 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:213–223 | processFindFormWithWhitespaceOnlyLastNameReturnsAllOwners() |
| 528 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:225–235 | processFindFormNoOwnersFound() |
| 529 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:237–248 | initUpdateOwnerForm() |
| 530 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:250–260 | processUpdateOwnerFormSuccess() |
| 531 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:262–267 | processUpdateOwnerFormUnchangedSuccess() |
| 532 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:269–281 | processUpdateOwnerFormHasErrors() |
| 533 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:283–296 | showOwner() |
| 534 | src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java:298–316 | processUpdateOwnerFormWithIdMismatch() |
| 535 | src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java | Create file |
| 536 | src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java:16–16 | Package declaration |
| 537 | src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java:18–21 | Imports |
| 538 | src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java:23–23 | OwnerTests |
| 539 | src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java:25–36 | addPetAddsPersistedPet() |
| 540 | src/test/java/org/springframework/samples/petclinic/owner/OwnerTests.java:38–49 | addPetDoesNotAddDuplicatePet() |
| 541 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java | Create file |
| 542 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:17–17 | Package declaration |
| 543 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:19–43 | Imports |
| 544 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:51–55 | PetControllerTests |
| 545 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:57–57 | TEST_OWNER_ID |
| 546 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:59–59 | TEST_PET_ID |
| 547 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:61–62 | mockMvc |
| 548 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:64–65 | owners |
| 549 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:67–68 | types |
| 550 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:70–87 | setup() |
| 551 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:89–95 | initCreationForm() |
| 552 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:97–105 | processCreationFormSuccess() |
| 553 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:107–108 | ProcessCreationFormHasErrors |
| 554 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:110–121 | processCreationFormWithBlankName() |
| 555 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:123–134 | processCreationFormWithDuplicateName() |
| 556 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:136–147 | processCreationFormWithMissingPetType() |
| 557 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:149–163 | processCreationFormWithInvalidBirthDate() |
| 558 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:165–179 | processCreationFormWithDataIntegrityViolation() |
| 559 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:181–187 | initUpdateForm() |
| 560 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:191–199 | processUpdateFormSuccess() |
| 561 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:201–212 | processUpdateFormWithSameName() |
| 562 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:214–215 | ProcessUpdateFormHasErrors |
| 563 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:217–230 | processUpdateFormWithDuplicateName() |
| 564 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:232–242 | processUpdateFormWithInvalidBirthDate() |
| 565 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:244–254 | processUpdateFormWithBlankName() |
| 566 | src/test/java/org/springframework/samples/petclinic/owner/PetControllerTests.java:256–270 | processUpdateFormWithDataIntegrityViolation() |
| 567 | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java | Create file |
| 568 | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java:17–17 | Package declaration |
| 569 | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java:19–34 | Imports |
| 570 | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java:41–43 | PetTypeFormatterTests |
| 571 | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java:45–46 | types |
| 572 | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java:48–48 | petTypeFormatter |
| 573 | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java:50–53 | setup() |
| 574 | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java:55–61 | testPrint() |
| 575 | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java:82–95 | makePetTypes() |
| 576 | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java:63–68 | shouldParse() |
| 577 | src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java:70–76 | shouldThrowParseException() |
| 578 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java | Create file |
| 579 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:17–17 | Package declaration |
| 580 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:19–32 | Imports |
| 581 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:39–41 | PetValidatorTests |
| 582 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:43–43 | petValidator |
| 583 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:45–45 | pet |
| 584 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:47–47 | petType |
| 585 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:49–49 | errors |
| 586 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:51–51 | petName |
| 587 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:53–53 | petTypeName |
| 588 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:55–55 | of() |
| 589 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:57–63 | setUp() |
| 590 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:65–68 | supportsPetClass() |
| 591 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:70–73 | doesNotSupportNonPetClass() |
| 592 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:75–85 | validate() |
| 593 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:87–88 | ValidateHasErrors |
| 594 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:90–100 | validateWithInvalidPetName() |
| 595 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:102–111 | validateWithInvalidPetType() |
| 596 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:113–123 | validateWithInvalidBirthDate() |
| 597 | src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java:125–135 | validateWithLongPetName() |
| 598 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java | Create file |
| 599 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:17–17 | Package declaration |
| 600 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:19–36 | Imports |
| 601 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:44–47 | VisitControllerTests |
| 602 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:49–49 | TEST_OWNER_ID |
| 603 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:51–51 | TEST_PET_ID |
| 604 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:53–54 | mockMvc |
| 605 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:56–57 | owners |
| 606 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:59–66 | init() |
| 607 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:68–73 | initNewVisitForm() |
| 608 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:75–84 | processNewVisitFormSuccess() |
| 609 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:86–94 | processNewVisitFormHasErrors() |
| 610 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:96–107 | processNewVisitFormHasErrorsWhenVisitDateIsNotInFuture() |
| 611 | src/test/java/org/springframework/samples/petclinic/owner/VisitControllerTests.java:109–119 | processNewVisitFormHasErrorsWhenDescriptionIsTooLong() |
| 612 | src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java | Create file |
| 613 | src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java:1–1 | Package declaration |
| 614 | src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java:3–24 | Imports |
| 615 | src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java:26–27 | PetClinicConcurrencyTests |
| 616 | src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java:29–30 | port |
| 617 | src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java:32–33 | ownerRepository |
| 618 | src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java:35–132 | testDuplicatePetNameRaceConditionIsBlocked() |
| 619 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java | Create file |
| 620 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java:17–17 | Package declaration |
| 621 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java:19–30 | Imports |
| 622 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java:32–33 | PetClinicIntegrationTests |
| 623 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java:35–36 | port |
| 624 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java:38–39 | vets |
| 625 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java:41–45 | findAll() |
| 626 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java:47–52 | ownerDetails() |
| 627 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java:54–59 | ownerList() |
| 628 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java:61–70 | petFormLocalization() |
| 629 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java:72–81 | visitFormLocalization() |
| 630 | src/test/java/org/springframework/samples/petclinic/PetClinicIntegrationTests.java:83–85 | main() |
| 631 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java | Create file |
| 632 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:17–17 | Package declaration |
| 633 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:19–47 | Imports |
| 634 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:49–53 | PostgresIntegrationTests |
| 635 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:55–56 | port |
| 636 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:58–59 | vets |
| 637 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:61–64 | available() |
| 638 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:76–80 | findAll() |
| 639 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:82–87 | ownerDetails() |
| 640 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:89–89 | PropertiesLogger |
| 641 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:66–74 | main() |
| 642 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:91–91 | getLog() |
| 643 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:93–93 | environment |
| 644 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:95–95 | isFirstRun |
| 645 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:133–141 | findPropertiesPropertySources() |
| 646 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:106–131 | printProperties() |
| 647 | src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java:97–104 | onApplicationEvent() |
| 648 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java | Create file |
| 649 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:17–17 | Package declaration |
| 650 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:19–42 | Imports |
| 651 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:72–76 | ClinicServiceTests |
| 652 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:78–79 | owners |
| 653 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:81–82 | types |
| 654 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:84–85 | vets |
| 655 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:87–87 | unpaged() |
| 656 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:89–96 | shouldFindOwnersByLastName() |
| 657 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:98–107 | shouldFindSingleOwnerWithPet() |
| 658 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:109–126 | shouldInsertOwner() |
| 659 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:128–145 | shouldUpdateOwner() |
| 660 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:185–204 | shouldUpdatePetName() |
| 661 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:217–235 | shouldAddNewVisitForPet() |
| 662 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:237–251 | shouldFindVisitsByPetId() |
| 663 | src/test/java/org/springframework/samples/petclinic/service/EntityUtils.java | Create file |
| 664 | src/test/java/org/springframework/samples/petclinic/service/EntityUtils.java:17–17 | Package declaration |
| 665 | src/test/java/org/springframework/samples/petclinic/service/EntityUtils.java:19–22 | Imports |
| 666 | src/test/java/org/springframework/samples/petclinic/service/EntityUtils.java:33–33 | EntityUtils |
| 667 | src/test/java/org/springframework/samples/petclinic/service/EntityUtils.java:43–51 | getById() |
| 668 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:147–155 | shouldFindAllPetTypes() |
| 669 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:157–183 | shouldInsertPetIntoDatabaseAndGenerateId() |
| 670 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:206–215 | shouldFindVets() |
| 671 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:253–277 | shouldFailToInsertDuplicatePetNameForSameOwner() |
| 672 | src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java:279–313 | shouldAllowSamePetNameForDifferentOwners() |
| 673 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java | Create file |
| 674 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java:17–17 | Package declaration |
| 675 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java:19–36 | Imports |
| 676 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java:44–47 | CrashControllerIntegrationTests |
| 677 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java:49–50 | port |
| 678 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java:52–53 | rest |
| 679 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java:55–72 | triggerExceptionJson() |
| 680 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java:74–90 | triggerExceptionHtml() |
| 681 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerIntegrationTests.java:92–94 | TestConfiguration |
| 682 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java | Create file |
| 683 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java:17–17 | Package declaration |
| 684 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java:19–21 | Imports |
| 685 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java:31–31 | CrashControllerTests |
| 686 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java:33–33 | CrashController() |
| 687 | src/test/java/org/springframework/samples/petclinic/system/CrashControllerTests.java:35–39 | triggerException() |
| 688 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java | Create file |
| 689 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java:1–1 | Package declaration |
| 690 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java:3–16 | Imports |
| 691 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java:25–25 | I18nPropertiesSyncTest |
| 692 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java:27–27 | I18N_DIR |
| 693 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java:29–29 | BASE_NAME |
| 694 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java:31–31 | PROPERTIES |
| 695 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java:33–33 | compile() |
| 696 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java:35–35 | compile() |
| 697 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java:37–37 | compile() |
| 698 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java:39–84 | checkNonInternationalizedStrings() |
| 699 | src/test/java/org/springframework/samples/petclinic/system/I18nPropertiesSyncTest.java:86–136 | checkI18nPropertyFilesAreInSync() |
| 700 | src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java | Create file |
| 701 | src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java:17–17 | Package declaration |
| 702 | src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java:19–28 | Imports |
| 703 | src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java:30–33 | WelcomeControllerTests |
| 704 | src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java:35–36 | mockMvc |
| 705 | src/test/java/org/springframework/samples/petclinic/system/WelcomeControllerTests.java:38–41 | welcome() |
| 706 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java | Create file |
| 707 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java:17–17 | Package declaration |
| 708 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java:19–39 | Imports |
| 709 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java:45–48 | VetControllerTests |
| 710 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java:50–51 | mockMvc |
| 711 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java:53–54 | vets |
| 712 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java:56–62 | james() |
| 713 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java:64–74 | helen() |
| 714 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java:76–82 | setup() |
| 715 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java:84–92 | showVetListHtml() |
| 716 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java:94–101 | showVetListRedirectsOutOfBoundsPageToFirstPage() |
| 717 | src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java:103–109 | showResourcesVetList() |
| 718 | src/test/java/org/springframework/samples/petclinic/vet/VetTests.java | Create file |
| 719 | src/test/java/org/springframework/samples/petclinic/vet/VetTests.java:16–16 | Package declaration |
| 720 | src/test/java/org/springframework/samples/petclinic/vet/VetTests.java:18–21 | Imports |
| 721 | src/test/java/org/springframework/samples/petclinic/vet/VetTests.java:26–26 | VetTests |
| 722 | src/test/java/org/springframework/samples/petclinic/vet/VetTests.java:28–39 | serialization() |

## v38 verification

- All 1,422 learning constraints and 188 mapped directed references checked against the actual assigned replay steps: no violations. The existing 188 references are a subset of the learning constraints, not extra unique constraints.
- Simulated all 722 forward and 722 reverse transitions; checked file counts, coordinate counts, original line numbers, selected-range visibility, future block exclusion and empty-file creation.
- All 641 inline block-copy actions returned their exact original excerpts without changing the replay or selection. All 81 completed files match the original source text exactly.
- Validated every legacy prefix mapping for v1 (761 blocks), v2 (641 grouped blocks) and v3 (722 file/block events), plus a simulated old-session restore, connection navigation/return, browser Back, persisted stepwise preference and full-source clipboard content.
- Legacy progress resumes at the smallest new prefix containing all previously introduced events; this may reveal additional prerequisites. Coordinate identities, pinned source assets, and nanoGPT application unchanged.
- Stepwise Java context includes license/Javadoc and closing delimiters associated with the mapped blocks; the original source is fully available with the toggle OFF. This is an educational view, not a guarantee that partial intermediate code compiles.
- Real browser layout/clipboard and GitHub Pages deployment were not independently verified.

## Latest editor refinements

- Copy icon inset increased from 1px to 4px; icon height is constrained to the visible highlight so even single-line selections fit. Added Close all tabs next to the tab strip, disabled with no tabs. Closing all clears active file/selection and exits Connections mode while preserving replay step and introduced files. Back/Forward, reload and continued replay verified in simulated DOM.
- All selected block positions checked in simulation (641 PetClinic, 140 nanoGPT); exact clipboard content checked on reopening a linked block. Live-browser geometry and deployment remain unverified.
