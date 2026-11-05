# Decisions

## Code review processes
- Open the project branch and check the app works + linting check with tools
- Review the code and leave comments if something needs attention according to the course's checklist (functionality, design, complexity, naming, comments, documentation)
- Be constructive and find positives too
- Request changes or validate the code
- Authors assign themselves to their PRs and request a reviewer on GitHub when ready. Reviewers should respond promptly; authors should address feedback promptly and ask on Discord if a discussion is needed.
- Request review from teammates who depend on a changed interface. Peer reviewers can review implementation code. Get at least one teammate approval and passing CI before merging.
- Write reviews in English. Comment on specific code and its effect, ask questions when intent is unclear, and mention what works well.

More details and tips [here](https://github.com/swent-epfl/public/blob/main/project/README.md#reviewing-code)

## Communication protocol
- Use Discord for conflict and discussion between the team relating to code
- For complex merges and conflicts, we choose merging to avoid future issues… We send a message on the dedicate merge issues channel on Discord and mention the concerned parties with conflicting code for organizing a discussion
- Use Whatsapp for agreeing on the location of in person meetings

## Naming conventions
- Use the standard naming conventions for commits ([see here](https://www.conventionalcommits.org/en/v1.0.0/)) and branches ([see here](https://conventionalbranch.org/))

### Pull request titles and descriptions
- Title PRs like commits: `<type>[optional scope]: <short description>` (for example, `feat: add group creation`). Use a concise, descriptive outcome.
- In the description, explain what the change does for users and why, link the related task, and state how it was checked. Mention dependencies or known limitations when they affect reviewers. For UI changes, include a screenshot when useful.
- Keep the description focused on the feature and observable behavior; implementation details belong in the code and review discussion.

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

# UI conventions

The app is built with Jetpack Compose and Material 3. Prefer its components and
the shared app theme over screen-specific styling so screens feel like one
product and remain consistent in light and dark mode.

## Screen structure

Use `Scaffold` for screens with app bars or other persistent chrome. Put the
shared top and bottom bars in its `topBar` and `bottomBar` slots, and apply the
`innerPadding` passed to the content lambda so content is not obscured. Keep
screen content scrollable when it may exceed the available height, including
when the keyboard is open.

Keep composables focused on rendering UI and forwarding user actions through
callbacks. Collect screen state from the ViewModel and render from that state;
keep business logic out of composables. ViewModels depend on repository
interfaces and must not import Firebase or repository implementations.

## Shared components

Use `AppTopBar` and `ScreenBottomBar` from `resources/ScreenBars.kt` rather
than creating screen-specific navigation bars. Primary signed-in screens show
the shared bottom bar; secondary screens use the shared top bar when they need
a title or back action.

Use a top-bar title that names the current destination. Put a back action in its
leading slot on secondary screens, and use trailing actions only for actions
relevant to that screen. The bottom bar is for primary destinations; reflect the
current destination in its selected tab and route tab presses through callbacks.
Keep placeholder destinations on the shared navigation rather than adding
screen-specific navigation controls.

## Layout and components

Use Material 3 components (`Button`, `TextButton`, `OutlinedTextField`, and
similar) for standard controls. Prefer a clear hierarchy: one primary action,
secondary actions styled less prominently, and related content grouped
together. Use consistent spacing rather than one-off values; the existing
screens commonly use 8–16 dp between related elements and 16–24 dp for content
insets. Let content use available width where possible, and make long forms
scrollable instead of shrinking controls to fit.

Give interactive controls a comfortable touch target and a visible enabled,
disabled, loading, or error state where applicable. Provide meaningful
accessibility labels for icon-only actions; decorative icons should not
announce redundant descriptions.

## Theme colors

Use `MaterialTheme.colorScheme` or `LocalAppUiColors.current` from `ui/theme`
for screen colors. Keep `Color(0x...)` values in `ui/theme` only. Put new
reusable colors in the theme tokens so light and dark mode stay coordinated.
The app palette uses warm browns and neutrals with gold accents. Use semantic
roles such as primary, surface, background, and on-surface/text colors rather
than choosing a color by its raw value. Avoid hard-coded colors in screens.

Use `MaterialTheme.typography` for text hierarchy instead of assigning font
sizes ad hoc. Reserve custom type styling for intentional branding or emphasis,
and keep body text readable and adaptable to system font scaling.

## Back and bottom bar placement

Put a screen's back action in the leading slot of `AppTopBar`. Do not add a
second back button in screen content. Keep `ScreenBottomBar` at the bottom of
the scaffold, with the current destination selected and navigation/placeholder
actions wired to callbacks.

## Interaction and state

Represent loading, empty, error, and success/content states explicitly. Do not
leave a blank screen while data is loading or has failed. Keep actions disabled
when they cannot be used (for example, while a request is in progress), and
show progress feedback. When retrying is supported, make retry available from
the error state. Use inline validation or supporting text near the relevant
field when possible.

## Test tags

Declare stable Compose test tags in `resources/C.kt`, under `C.Tag`, and use
those constants with `Modifier.testTag`. Avoid duplicating literal tag strings
in screens and tests. Tags should identify controls by purpose, not by their
position or displayed copy, so tests remain stable when layout or wording
changes. Tests should prefer tags for interaction targets and assert the
user-visible state as well.
