# JDRNexus - Data Architecture & Conventions (Firestore)

This document defines the core architectural decisions and invariants for the NoSQL data model used in JDRNexus. All pull requests and new features must strictly adhere to these rules.

### 1. General File Implementation & Root Definitions
* **Unified Document Model:** All items (files, character sheets, folders) are stored in a single flat collection as `JdrDocument` entities. Their behavior and UI representation are dictated by their `type` attribute.
* **Personal Root:** The root of a user's personal space is represented by an empty string `""` as the parent folder value. `""` is fully queryable in Firestore and must never be used as an actual document ID.
* **Group Root (Pseudo-Root):** Every campaign group automatically generates an immutable, hidden document upon creation to serve as the group's entry point. 
* **Invariant:** The ID of a group's root document is **exactly the same** as the `groupId`. Its type is explicitly `GROUP_ROOT`. This elegantly routes all root queries through standard container-fetching logic while protecting the root from standard folder operations (renaming, deletion).

### 2. Creation and Ownership (Single Source of Truth)
* **Rule:** Every document always has a single `ownerId` and fundamentally exists in that user's personal space.
* **Concept:** A campaign group does not "own" files; it acts as a **view by reference**.
* **Action:** Creating a file directly inside a group is an atomic operation that creates the file in the user's personal space AND shares it with the group simultaneously. This guarantees there are no "orphaned" files.

### 3. Absolute Context & Placements (The Map Pattern)
* **Rule:** A single document cannot exist in multiple folders within the same campaign group. 
* **Implementation:** The document's location is managed via a Map (`placements: Map<String, Placement>`) where the Key is the `groupId` (or `"personal"`) and the Value is a Tuple/Object containing the `folderId` and a visibility flag. This mathematically guarantees one location per context and prevents cross-group context leaks.

### 4. Visibility & The "Secret GM" Rule
* **Rule:** Placements include a visibility flag (e.g., `isHidden: Boolean`) inside the Map tuple.
* **Concept:** Game Masters (and players) can place documents in a shared group folder while keeping them invisible to other participants. 
* **Action:** The GM can prepare campaign lore, monsters, or rules directly inside the group's architecture with `isHidden = true`. When the time is right during the session, the GM toggles this flag to reveal the document instantly to the players.

### 5. Explicit Sharing & Container Isolation (Bulk Share)
* **Rule:** The contents of a shared container are strictly isolated by their context. Sharing a folder does **not** automatically auto-sync or share its future children.
* **Concept:** If you add a new personal draft to a folder in your Personal Space that happens to be shared with a group, that new draft remains strictly personal until you explicitly share it.
* **Action:** To share a whole folder of rules or lore, the app provides a "Bulk Share" action that iterates over the current children at time *T* and adds the group placement to them in an atomic batch. Future additions require explicit sharing, preventing accidental leaks of private notes.

### 6. Container-Only Hierarchy
* **Rule:** Only documents matching the `isContainer` condition (`type == DocumentType.FOLDER || type == DocumentType.GROUP_ROOT`) are allowed to act as parents.
* **Concept:** A text file, character sheet, or any other non-container item cannot be added as a folder ID in a `placements` Map. The hierarchy strictly relies on containers holding items.

### 7. Deletion vs. Unsharing (Revocation)
* **Rule:** Because a document is unique (Single Source of Truth), deleting it removes it globally across the entire application.
* **Permissions:** Only the explicit owner of a document can **delete** it. Game Masters (Admins) cannot delete a player's file, but they can **unshare/remove** it from the campaign workspace.
* **Cascading Rules for Containers:**
  * If a folder is removed from a group (unshared), a recursive cascading unshare must occur: all children inside it must also lose their group access (their placement key for that group is removed) to prevent them from becoming ghost files.
  * If a folder is deleted by its owner, only the descendant files belonging to that same owner are deleted. Descendants belonging to other users are NOT deleted; they merely lose this specific parent placement.