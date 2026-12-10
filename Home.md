## Project links

- [Figma — M2 version](https://www.figma.com/design/ZjG9mZc75jXXEqUHVstTES/JDRNexus?version-id=2421135586627573764&node-id=841-369) (named version "M2", page "M2": screens grouped by the 6 user flows, plus planned screens)
- [Figma — current mockups](https://www.figma.com/design/ZjG9mZc75jXXEqUHVstTES/App-design?node-id=0-1)
- [Scrum board — product and sprint backlogs](https://github.com/orgs/JDRNexus-Swent/projects/1)
- [Team Collaboration Decisions — reviews, communication, naming and meetings](https://github.com/JDRNexus-Swent/App-project/wiki/Team%E2%80%90Collaboration%E2%80%90Decisions)
- [Data Architecture & Conventions (Firestore)](https://github.com/JDRNexus-Swent/App-project/wiki/Data-Architecture-&-Conventions-(Firestore))
- [Testing conventions](https://github.com/JDRNexus-Swent/App-project/wiki/Testing-conventions)
- [UI conventions](https://github.com/JDRNexus-Swent/App-project/wiki/UI-conventions)

## M2 APK

The M2 APK is in the Artifacts section (`jdrnexus-debug-apk`) of this GitHub Actions run on `main`: [Demo APK run 43344045340](https://github.com/JDRNexus-Swent/App-project/actions/runs/43344045340) (commit `f7ae452`).

## Architecture Diagram (M3)

![JDRNexus app architecture, M3](https://raw.githubusercontent.com/wiki/JDRNexus-Swent/App-project/architecture/jdrnexus-architecture-m3.png)

Drawn from `main` at `055431e` (10 Dec 2026) together with the pull requests merged for M3: session reminders, the GM join notification, joining a group from the Map, deleting in Files and leaving a group. Arrows mean "depends on". Each ViewModel card names its main repositories; in a column with several repositories, the implementations are in the same order. Dashed boxes and arrows are planned: push notifications outside the app (#287), city search on the Map (#182) and a group cover image chosen by the GM (#519).

To update it, download [`jdrnexus-architecture-m3.excalidraw`](https://raw.githubusercontent.com/wiki/JDRNexus-Swent/App-project/architecture/jdrnexus-architecture-m3.excalidraw) and open it on [excalidraw.com](https://excalidraw.com), or edit [`create_m3_excalidraw.py`](https://raw.githubusercontent.com/wiki/JDRNexus-Swent/App-project/architecture/create_m3_excalidraw.py) and run it again. Then replace the PNG in the wiki's `architecture/` folder.

Earlier version: [M2 architecture diagram](https://raw.githubusercontent.com/wiki/JDRNexus-Swent/App-project/architecture/jdrnexus-architecture-m2.png) (13 Nov 2026, with its [Excalidraw source](https://raw.githubusercontent.com/wiki/JDRNexus-Swent/App-project/architecture/jdrnexus-architecture-m2.excalidraw)).
