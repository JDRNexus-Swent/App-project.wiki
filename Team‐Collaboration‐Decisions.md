# Decisions

## Code review processes
- Open the project branch and check the app works + linting check with tools
- Review the code and leave comments if something needs attention according to the course's checklist (functionality, design, complexity, naming, comments, documentation)
- Be constructive and find positives too
- Request changes or validate the code  
More details and tips [here](https://github.com/swent-epfl/public/blob/main/project/README.md#reviewing-code)

## Communication protocol
- Use Discord for conflict and discussion between the team relating to code
- For complex merges and conflicts, we choose merging to avoid future issues… We send a message on the dedicate merge issues channel on Discord and mention the concerned parties with conflicting code for organizing a discussion
- Use Whatsapp for agreeing on the location of in person meetings

## Naming conventions
- Use the standard naming conventions for commits ([see here](https://www.conventionalcommits.org/en/v1.0.0/)) and branches ([see here](https://conventionalbranch.org/))

## Standup meetings
- Monday & Wednesday evenings

## Time budget for working on the project 
- Follow the course recommended time budget and discuss each week if some member will have exceptions to distribute tasks accordingly

## Usage of AI
- Agents might be used to help with coding, testing, and documentation according to the course policy. Mention contributions and own the result.

## Coding conventions

### Language, naming and formatting

- Use Kotlin and Jetpack Compose.
- Use descriptive English names.
- Use `PascalCase` for classes, interfaces, and UI composables: `AuthViewModel`, `WorkspaceRepository`, `HomeScreen`.
- Use `camelCase` for ordinary functions and properties: `signInWithGoogle`, `currentFolderId`.
- Use `UPPER_SNAKE_CASE` for constants.
- Use names that describe responsibilities, such as `Screen`, `ViewModel`, and `Repository`.
- Let **ktfmt** handle formatting rather than manually choosing indentation and line wrapping. Run `./gradlew ktfmtFormat` to format and `./gradlew ktfmtCheck` to verify.

### Architecture and state

- Follow MVVM: screens display state and forward user actions; ViewModels manage screen state; repositories manage data access.
- ViewModels depend on repository **interfaces**, not concrete implementations.
- Keep Firebase access inside the model/repository layer.
- Supply repository dependencies from outside the ViewModel so tests can replace them with fakes.
- Keep mutable screen state private and expose read-only state, such as `StateFlow`.
- Use coroutines for asynchronous operations. Blocking network or disk operations must not run on the main thread.
- Represent loading and failures explicitly so the UI can respond appropriately.

### Tests and quality checks

- All new code must come with unit tests, as required by the repository rules.
- Add UI or integration tests where needed to verify user interactions and data access.
- Test observable behaviour, including relevant error cases.
- Before submitting, run `./gradlew check` and `./gradlew ktfmtCheck`.
- Run relevant device/emulator tests separately. 
- Resolve failing CI checks before merging.
