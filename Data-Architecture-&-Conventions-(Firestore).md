# JDRNexus - Data Architecture & Conventions (Firestore)
 
This document defines the architectural decisions and invariants of the NoSQL data model used in JDRNexus. All pull requests and new features must adhere to these rules. When a rule must change, change this document in the same PR.
 
Sections marked **(proposed)** are defaults that still need a team decision. Moving documents between folders is **out of scope** for now (the UI is not designed yet).
 
---
 
## 1. Data model
 
### 1.1 One flat collection
 
All items (text files, character sheets, folders, group roots) are stored in a single flat collection `documents` as `JDRFile` entities. Their behavior and UI representation are dictated by `type`.
 
| Field | Type | Meaning |
|---|---|---|
| `id` | `String` | Document id. Never `""`. |
| `ownerId` | `String` | The user who owns the document. Only the owner can delete it. |
| `name` | `String` | Display name. |
| `type` | `DocumentType` | `FOLDER`, `TEXT`, `CHARACTER`, `GROUP_ROOT`. |
| `personalParentId` | `String` | Parent container in the owner's personal space. `""` = personal root. |
| `placements` | `Map<groupId, Placement>` | **Source of truth** for group placements: at most one entry per group. |
| `sharedGroupsIds` | `List<String>` | **Derived** from `placements.keys`. Used only for indexing and security rules. |
| `content` | `String` | Empty for containers. |
 
```
Placement = { folderId: String, isHidden: Boolean }
```
 
- `folderId` is the container that holds the document **inside that group** (the group root id for top-level items).
- Personal placement is **not** stored in `placements`. It lives in `personalParentId`, so there is no reserved `"personal"` key and `isHidden` never applies to the personal space.
### 1.2 Containers
 
`isContainer = type == FOLDER || type == GROUP_ROOT`.
 
Only containers may be referenced as a parent (`personalParentId` or `Placement.folderId`). Code must use `isContainer`, never compare against `FOLDER` directly.
 
### 1.3 Conventions for "empty" values
 
- **No `null` in stored documents.** Every field always has a value.
- `personalParentId == ""` means "personal root". `""` is queryable in Firestore. It must never be used as a document id.
- Empty collections are `emptyList()` / `emptyMap()`, meaning "none".
- The root of a group is identified by its id (the `groupId`), never by an empty value.
- `groupId` must not contain `.`, `/` or other special characters, since it is used as a map key and in dotted field paths (`placements.<groupId>.folderId`). Auto-generated Firestore ids satisfy this.
- Use named constants (`PERSONAL_ROOT = ""`), not literals.
### 1.4 Identifier uniqueness
 
All ids (documents and groups) come from the same generator (`getNewUid()`) and live in a single collection, so ids are unique across the whole application, including across groups. A group root reuses its `groupId` as document id, which is collision-free for that reason. Ids must never be derived from user input.
 
---
 
## 2. Group root (pseudo-root)
 
Every campaign group generates one root document at creation.
 
- `id == groupId`, `type == GROUP_ROOT`.
- `ownerId` is the GM at creation time. **It is never used for authorization.** Authorization uses the group's `gameMasterId` / `participantIds`.
- `name` is a **copy of the group name**. The group document is the source of truth. Creating the group and its root, and renaming the group and its root, are each done in **one `WriteBatch`**.
- `sharedGroupsIds == [groupId]` so members can read it through the standard group read rule.
- `placements` is empty. This is the single exception to the invariant "keys of `placements` == `sharedGroupsIds`" (see 4).
- It has **no personal placement**. It is an exception to the rule of section 3. Personal-space queries (`getPersonalRootFiles`, personal folder listing) must exclude `GROUP_ROOT` through one shared filter in the repository.
- Top-level items of a group have `placements[groupId].folderId == groupId`.
- It is immutable for users: no manual rename, delete or unshare. Its name only changes with the group's.
---
 
## 3. Creation and ownership
 
1. Every document except `GROUP_ROOT` has exactly one `ownerId` and exists in its owner's personal space (`personalParentId` always has a value).
2. A group does not own files. It is a view by reference.
3. Creating a document directly inside a group is **one atomic operation**: create the document in the owner's personal space **and** add the group placement. There are no orphan files.
4. The creation target must be a container the creator can see in that group.
---
 
## 4. Placements and uniqueness
 
- A document appears at most once per group, because `placements` is keyed by `groupId`. Duplication inside a group is impossible by construction.
- `placements` and `sharedGroupsIds` are always written together, in the same `update`, through a single helper (`withPlacement(groupId, folderId, isHidden)` / `withoutPlacement(groupId)`). Never write them by hand and never use `arrayUnion` / `arrayRemove` on `sharedGroupsIds` alone.
- Invariant: `placements.keys == sharedGroupsIds` (as sets), except for `GROUP_ROOT`. Security rules enforce it on every write.
- Invariant: **if a document is in a group, its parent in that group is in that group** (the chain ends at the group root). This is what makes tree traversal from the root reliable.
- The personal tree and each group tree are **independent**. Sharing or unsharing never changes `personalParentId`.
### Queries
 
- Everything in group `G`: `whereArrayContains("sharedGroupsIds", G)`.
- Children of `F` in `G`: `array-contains G` **and** `whereEqualTo("placements.G.folderId", F)` (equality only, no composite index per group).
- Sorting is done client-side. Do not create composite indexes per `groupId`.
- Never fetch a broader set than the security rules authorize: a list query that could return an unreadable document fails entirely. The query must be designed so the rules accept it. Client-side filtering is never a security boundary.
---
 
## 5. Visibility ("Secret GM")
 
- `Placement.isHidden` marks a document as not yet revealed to other participants of that group.
- The GM can prepare lore, monsters or rules with `isHidden = true`, then toggle the flag to reveal them during the session.
- **`isHidden` is a display preference, not a security boundary.** Hidden documents are downloaded by every member and filtered client-side. Never store sensitive data relying on it.
- The filter lives in **one** place (repository or use case). No screen filters on its own.
- Invariant: **a visible document has a visible parent** in that group. Hiding a container hides its descendants. Revealing a container does not reveal its children. Enforced at write time.
- The owner of a document toggles its own placement. The GM may hide any document in the group, but only reveals their own **(proposed)**.
---
 
## 6. Explicit sharing and container isolation
 
- Sharing a container does **not** share its current or future children. A new personal draft added to a shared personal folder stays personal until explicitly shared.
- To share a document, the target must be a container already in that group (or the group root).
- A user can only share documents they own.
- **Share options.** When sharing a document or container from the personal space, the user chooses two independent options:
  - **Hide**: the shared placement starts with `isHidden = true`, to be revealed later (section 5). Default: off.
  - **Include children** (containers only): Bulk Share. Default: off, so sharing stays explicit and nothing private leaks.
- **Bulk Share** (Include children) shares the container and **all its descendants at time T** (recursively through the personal tree) in one atomic batch. The personal structure is mirrored: the shared container goes into the chosen destination folder, and every descendant is placed under the group placement of its personal parent. Later additions need explicit sharing.
  - A document already placed in the group keeps its placement (no move, no change of `isHidden`); its own children are placed under it.
  - If Hide is on, every document shared by the operation is hidden. If the destination folder is hidden, Hide is forced on (visibility invariant, section 5).
  - The UI shows how many documents will be shared before confirmation. The operation is refused above the batch limit (see 10).
---
 
## 7. Unsharing and deletion
 
### 7.1 Principles
 
- A document is unique, so deleting it removes it **globally**.
- **Only the owner deletes.** The GM cannot delete a player's document, but can unshare it from the group.
- Unsharing never deletes a document. The document stays in its owner's personal space.
- Firestore has no cascades. Every cascade below is performed by the repository inside a `WriteBatch`.
### 7.2 The single rule: when a container leaves a group
 
From the group's point of view, **unsharing and deleting a container have the same effect**. The same rule applies to both.
 
When a container `F` leaves group `G`:
 
1. **Leaving set `L`** = `F` + every descendant of `F` in the group tree of `G` that is **owned by the same owner as `F`**. "Descendant in the group tree" means reachable transitively through `placements[G].folderId`, including through containers owned by other users.
2. Every document in `L` loses its placement in `G` (`placements` and `sharedGroupsIds` updated together).
3. Every other document of `G` whose parent is in `L` (documents owned by **other users**) is **reattached**:
   - to the nearest ancestor (walking up `placements[G].folderId`) that is not in `L`;
   - to the group root `G` if there is none;
   - if the new parent is hidden, the reattached document becomes hidden too (visibility invariant, section 5).
4. Documents not in `L` whose parent is not in `L` are untouched, including descendants of reattached documents.
Rationale: the owner's content leaves the group with the container, nothing owned by someone else is lost or silently removed, and the invariant "the parent is in the group" always holds. The GM can then reorganize or unshare what was reattached.
 
The "same owner" is the owner of the **container being unshared**, not the user who triggers the action. If the GM unshares a player's folder, the player's documents leave and the GM's and other players' documents are reattached.
 
### 7.3 Unsharing
 
- Applies to **one group `G`** only. Placements in other groups are untouched.
- Non-container: remove its placement in `G`. Nothing else changes.
- Container: apply the rule of 7.2.
- Who can unshare: the owner (own documents) and the GM (any document of the group). `GROUP_ROOT` can never be unshared.
### 7.4 Deleting
 
- Non-container: delete it, then apply the rule of 7.2 for each group it is in if it is a container (a non-container has no children, so nothing to reattach).
- Container `F`: the **deleted set `D`** is `F` plus all its descendants **in the owner's personal tree** (all owned by the same user, by construction). `D` is deleted.
- Deleting a container is equivalent to **unsharing it from every group it belongs to** (rule 7.2, applied to every container of `D` in each of its groups) and then deleting `D`.
  - For a group `G`, the leaving set is every document of `D` that is in `G`, plus the same-owner descendants (in the group tree) of the containers of `D` that are in `G`.
  - Documents owned by someone else are **never deleted**; they are reattached.
  - A document of the owner that sits under `F` only in a group tree (not in the personal tree) is **not deleted**, only unshared from `G`.
### 7.5 Required security-rule exceptions
 
Normally only the owner can write a document. The cascades above write documents the actor does not own, so the rules need two narrow exceptions, each verifying a **diff** (no other field may change):
 
1. **Unshare (GM):** the GM of group `G` may remove the key `G` from `placements` and `sharedGroupsIds` of any document.
2. **Reattach (any member of `G`):** `placements[G].folderId` may change only if the previous parent **no longer belongs to `G` after the batch**: `!existsAfter(old) || !(G in getAfter(old).data.sharedGroupsIds)`. The new parent must be a container in `G`, and `isHidden` may only change from `false` to `true`.
**Known risk:** rules are limited in document-access calls (`get` / `exists` / `getAfter`) per request, and the limit is much lower for batched writes than for the size of a batch. A large cascade could be refused by the rules even if it is under 500 writes. This must be verified in the emulator (does accessing the same parent from several writes count once?). **Chosen fallback:** drop exception 2 and rely on tolerant reads (7.7). Documents whose parent left the group are resolved at read time (nearest valid ancestor, else the group root) and no other user's document is written.
 
### 7.6 Algorithm (repository)
 
1. For each affected group `G`, run **one** query `whereArrayContains("sharedGroupsIds", G)` (authorized by the rules for members) and rebuild the group tree in memory.
2. For deletion, also load `D` through the personal tree (`personalParentId` chain).
3. Compute the leaving set `L` per group, the documents to reattach and their new parents (7.2).
4. In **one** batch: delete `D` (deletion only), update the documents of `L` (remove the placement), update the reattached documents.
5. If the batch would exceed 500 writes, **refuse** with an explicit error. Do not split: a partial cascade would leave dangling placements.
### 7.7 Safety net: tolerant reads
 
Concurrent writes (a player placing a document in a folder at the moment it leaves the group) can still produce a placement whose parent is gone or no longer in the group. Reads must treat such a document as sitting at the group root rather than dropping it, and a later write repairs the placement. This is a fallback, not a replacement for 7.2.
 
---
 
## 8. Permissions matrix
 
"Owner" is the owner of the document concerned. "GM" is the group's GM, acting on any document of the group.
 
| Action | Owner | GM | Other member | Non-member |
|---|---|---|---|---|
| Read a visible doc of the group | yes | yes | yes | no |
| Read a hidden doc | yes | yes | no (UI) | no |
| Create/share into a visible container | yes | yes | yes | no |
| Hide / reveal own placement | yes | yes | no | no |
| Hide another's placement | no | yes | no | no |
| Unshare a document from the group (recursive for containers, see 7) | own docs | any doc | no | no |
| Edit content / rename | yes | no | no | no |
| Delete | yes | no | no | no |
| Rename / delete / unshare `GROUP_ROOT` | no | no | no | no |
 
Reattachments are a side effect of unsharing or deleting a container (7.2): they are performed on other users' documents by whoever triggers the cascade, and only through the exceptions of 7.5.
 
---
 
## 9. Group lifecycle
 
- **Group deletion:** delete the group and its root. Unshare every document of the group (placements for that group removed). Personal documents are never deleted.
- **Member leaving or being removed:** their documents leave the group (rule 7.2 applies to their containers, so other members' documents are reattached). Their documents stay in their personal space.
- **Account deletion:** their documents are deleted (rule 7.4). Other members' documents under their folders are reattached.
- **GM change:** authorization follows `gameMasterId`, so the `ownerId` of the root is irrelevant.
---
 
## 10. Limits
 
- A `WriteBatch` holds at most 500 writes. Bulk Share, unshare and deletion of containers must count their writes up front and refuse beyond the limit (with an explicit message), rather than commit partially.
- Security rules limit document-access calls per request (see the risk in 7.5).
- A single document is limited to 1 MiB.
---
 
## 11. Where each invariant is enforced
 
| Invariant | Rules | Repository | UI | Test |
|---|---|---|---|---|
| One placement per group | structure | yes | | yes |
| `placements.keys == sharedGroupsIds` | yes | helper only | | yes (after each operation) |
| Parent is a container | yes | yes | yes | yes |
| Parent is in the same group | yes (via `getAfter`) | yes | | yes |
| Visible child has a visible parent | yes | yes | | yes |
| Only owner deletes | yes | | yes | emulator |
| GM can unshare others' docs | exception 7.5.1 | yes | | emulator |
| Reattach after unshare / delete | exception 7.5.2 | yes | | emulator |
| Same rule for unshare and delete | | one shared function | | yes |
| `GROUP_ROOT` immutable | yes | yes | yes | emulator |
| Group and root names stay equal | | batch | | yes |
| Personal queries exclude `GROUP_ROOT` | | single filter | | yes |
| `isHidden` filtering | no (not a boundary) | single place | | yes |
| Batch size limit | | yes | | yes |
 
Rules and batch behavior must be tested with the **Firebase emulator** (member / non-member / GM / owner), not only with mocks.
 
---