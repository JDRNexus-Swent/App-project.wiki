## Project links

- [Figma — M2 version](https://www.figma.com/design/ZjG9mZc75jXXEqUHVstTES/JDRNexus?version-id=2421135586627573764&node-id=841-369) (named version "M2", page "M2": screens grouped by the 6 user flows, plus planned screens)
- [Figma — current mockups](https://www.figma.com/design/ZjG9mZc75jXXEqUHVstTES/App-design?node-id=0-1)
- [Scrum board — product and sprint backlogs](https://github.com/orgs/JDRNexus-Swent/projects/1)
- [Team Collaboration Decisions — reviews, communication, naming and meetings](https://github.com/JDRNexus-Swent/App-project/wiki/Team%E2%80%90Collaboration%E2%80%90Decisions)
- [Data Architecture & Conventions (Firestore)](https://github.com/JDRNexus-Swent/App-project/wiki/Data-Architecture-&-Conventions-(Firestore))
- [Testing conventions](https://github.com/JDRNexus-Swent/App-project/wiki/Testing-conventions)
- [UI conventions](https://github.com/JDRNexus-Swent/App-project/wiki/UI-conventions)

## M2 APK

The M2 APK is in the Artifacts section (`jdrnexus-debug-apk`) of this GitHub Actions run on `main`: [Demo APK run 43326056734](https://github.com/JDRNexus-Swent/App-project/actions/runs/43326056734) (commit `1f4d6da`).

## Architecture Diagram (M2)

![JDRNexus app architecture, M2](https://raw.githubusercontent.com/wiki/JDRNexus-Swent/App-project/architecture/jdrnexus-architecture-m2.png)

Drawn from `main` at `1f4d6da` with the open PRs #241 and #250 merged (13 Nov 2026). Arrows mean "depends on". Dashed boxes and arrows are planned (profile, notifications, soundboard); dotted boxes are built but not used by the app yet; the red dashed box is the planned `DiceRepository` interface (#170); red arrows are places where a class uses a Firebase or Android class directly instead of its interface.

To update it, download [`jdrnexus-architecture-m2.excalidraw`](https://raw.githubusercontent.com/wiki/JDRNexus-Swent/App-project/architecture/jdrnexus-architecture-m2.excalidraw) and open it on [excalidraw.com](https://excalidraw.com), or edit [`create_m2_excalidraw.py`](https://raw.githubusercontent.com/wiki/JDRNexus-Swent/App-project/architecture/create_m2_excalidraw.py) and run it again. Then replace the PNG in the wiki's `architecture/` folder.
