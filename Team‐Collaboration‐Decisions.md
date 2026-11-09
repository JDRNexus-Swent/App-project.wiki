# Decisions

## Communication protocol
- Use Discord for conflict and discussion between the team relating to code (issues, task specific, PR opened and number of PR reviewed, tasks to do next ideas...)
- For complex merges and conflicts, we choose merging to avoid future issues… We send a message on the dedicate merge issues channel on Discord and mention the concerned parties with conflicting code for organizing a discussion
- Use Whatsapp for agreeing on the location of in person meetings

## Standup meetings
- Monday & Wednesday evenings

## Time budget for working on the project 
- Follow the course recommended time budget and discuss each week if some member will have exceptions to distribute tasks accordingly

## Usage of AI
- Agents might be used to help with coding, testing, and documentation according to the course policy. Mention contributions and own the result.

## Naming conventions
- Use the standard naming conventions for commits ([see here](https://www.conventionalcommits.org/en/v1.0.0/)) and branches ([see here](https://conventionalbranch.org/))

## Pull request titles and descriptions
- Title PRs like commits: `<type>[optional scope]: <short description>` (for example, `feat: add group creation`). Use a concise, descriptive outcome.
- In the description, explain what the change does for users and why, link the related task, and state how it was checked. Mention dependencies or known limitations when they affect reviewers. For UI changes, include a screenshot when useful.
- Keep the description focused on the feature and observable behavior; implementation details belong in the code and review discussion.
- Checkout the PULL_REQUEST_TEMPLATE.md

## Code review processes
- Open the project branch and check the app works + linting check with tools
- Review the code and leave comments if something needs attention according to the course's checklist (functionality, design, complexity, naming, comments, documentation)
- Be constructive and find positives too
- Request changes or validate the code
- Authors assign themselves to their PRs and request a reviewer on GitHub when ready. Reviewers should respond promptly; authors should address feedback promptly and ask on Discord if a discussion is needed.
- Request review from teammates who depend on a changed interface. Peer reviewers can review implementation code. Get at least one teammate approval and passing CI before merging.
- Write reviews in English. Comment on specific code and its effect, ask questions when intent is unclear, and mention what works well.

More details and tips [here](https://github.com/swent-epfl/public/blob/main/project/README.md#reviewing-code)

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

### Specific convetions
- Checkout the other convetions pages for UI, Testing and Firebase/Data architecture

