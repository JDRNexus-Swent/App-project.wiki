# JDRNexus: App Guide

## 1. What is JDRNexus?

JDRNexus is an Android app for **tabletop role-playing games** (JDR = *Jeu De Rôle*). A tabletop campaign usually needs several tools at once: paper character sheets, lore notes, maps and pictures, dice, background music and a group chat. JDRNexus puts them in one app that every member of the campaign shares.

**Who uses it**

- **Players** keep their character sheets, roll dice for the group and follow their HP and their turn during a session.
- **Game Masters (GM)** create a campaign group, invite and manage players, plan the next session, share documents with the group and run sessions. A session gives them a combat tracker built from the group's character sheets, a feed of player rolls, NPCs, the group's documents and a soundboard for ambience and sound effects.

**Core ideas**

| Concept | Meaning |
|---|---|
| **Personal space** ("Files" tab) | Your private storage of folders, character sheets, lore sheets and images. Only you can see it. It **works offline**, except image uploads. |
| **Campaign group** ("Campaigns" tab) | A party with one Game Master and players, with an optional description written by the GM. Whoever creates the group becomes its GM. Players join with a 6-character invitation code, or from the Map while its session has free seats. A player can leave a group. |
| **Group workspace** | The files a group shares. Members share items from their personal space into it, or create them there. It **needs an internet connection**. |
| **Planned session** | The date, time and place of a group's next session, set by the GM. It shows on the group card and on Home, and on the Map if the GM lists it publicly. |
| **Game session** | The "Play" screen. The GM gets a session dashboard and players get their character sheet. |
| **Soundboard** | Ambience playlists and one-shot sound effects. The audio files are stored on the device. |
| **Map** | Shows public sessions and your own groups' sessions, near you or near a city you search. You can read a game's details and join its group from there. |
| **Notifications** | Invitations, membership changes, campaign updates, new players (for the GM) and session reminders, in the in-app bell. Session reminders also arrive as Android notifications one hour before a session. |
| **Profile** | Your username, description, profile picture and a few stats. |

**Tech:** Kotlin + Jetpack Compose (MVVM), Firebase Auth (email/password + Google), Cloud Firestore (real-time sync and offline cache), Firebase Storage (profile pictures and image files), Cloud Functions (clean-up of deleted groups), WorkManager (session reminders), Room + Media3 (soundboard, local), Google Maps, the accelerometer (shake to roll), and SceneView/Filament for the 3D dice.

**Offline behaviour**

- When the device loses its connection, a **"You're offline"** banner appears under the top bar of every screen.
- These keep working: your personal space (except adding images and deleting), the file editors, the dice roller from Home and the soundboard. Changes sync when the connection comes back.
- Everything that needs the server is **blocked offline**: creating or joining groups (with a code or from the Map), invitations, leaving a group, editing its description, managing members, planning sessions, workspace actions, starting a game or changing the combat, and saving dice rolls to the group. Their buttons are disabled and a small **"Needs a connection"** hint appears next to them. If the connection drops while such a dialog is open, its confirm button turns off.
- **Signing out with unsynced changes** shows a warning first (see Home).

**Staying signed in:** when the app opens, it checks for a saved session (a spinner shows meanwhile). If you are already signed in it goes straight to **Home**, otherwise to **Sign In**. If the session ends while you use the app (it expired or the account was deleted), you are sent back to **Sign In**.

---

## 2. Navigation overview

Every screen, with an arrow to each screen it can open. Only Campaigns opens a game session, with **Play**: from the Map or from Home you go through Campaigns (see "Getting to a game session from the Map" below). `[tabs]` means the bottom bar (Home, Campaigns, Files, Map; see below). `←` is the back arrow or the Android back button, which returns to the previous screen. Screens without `[tabs]` have no bottom bar.

```
(launch: session check) ──► Home                      (a saved session)
                        ──► Sign In                   (no session)
(session ends, from any screen) ──► Sign In
(tap a session reminder in the phone's notifications) ──► Group Workspace

Sign In ──► Sign Up
        ──► Home                                      (signed in; Sign In leaves the back stack)

Sign Up ──► Home                                      (account created)
        ──► Sign In                                   ("Log in" or ←)

Home ──► Profile                                      (👤)
     ──► Notifications                                (🔔)
     ──► Dice Roller                                  (Dice tool; rolls not saved)
     ──► Soundboard (playback)                        (Soundboard tool, if a board was opened since sign-in)
     ──► Soundboard list                              (Soundboard tool, otherwise)
     ──► Map                                          (Near you: "See more")
     ──► Campaigns                                    (no-group card: "Go to Campaigns")
     ──► Campaigns, at a group's card                 (Recent groups: Manage)
     ──► Sign In                                      (Log out)
     ──► [tabs]

Profile ──► ←, [tabs]

Notifications ──► Group Workspace                     (membership change, campaign update,
                                                       "New player", session reminder)
              ──► Campaigns                           (invitation)
              ──► ←, [tabs]

Files (Personal Space) ──► Search (personal)          (🔍)
                       ──► Character editor           (character card, New character sheet)
                       ──► Lore editor                (lore card, New lore sheet)
                       ──► Image viewer               (image card)
                       ──► Character / Lore editor    (✏️ on a file card)
                       ──► ←, [tabs]                  (← goes up one folder first)

Search (personal) ──► Character editor / Lore editor  (a document result)
                  ──► Image viewer                    (an image result)
                  ──► Files, opened in that folder    (a folder result)
                  ──► ←

Campaigns ──► Profile                                 (👤)
          ──► Notifications                           (🔔)
          ──► Group Workspace                         (Enter workspace)
          ──► GM Session screen                       (Play, as GameMaster)
          ──► Player Session screen                   (Play, as player)
          ──► Manage group / Group members            (Manage group / See group members)
          ──► Plan session                            (Plan session / Edit session, GM)
          ──► [tabs]

Manage group / Group members ──► Campaigns            (after Delete group, or Leave group)
                             ──► ←, [tabs]

Plan session ──► ←                                    (also after Save or Cancel session)
             ──► [tabs]                               (asks before discarding changes)
             (Pick on map opens a full-screen map inside the same screen)

Group Workspace ──► Group Search                      (🔍)
                ──► Character editor                  (character card, Create → Character)
                ──► Lore editor                       (lore card, Create → Lore)
                ──► Image viewer                      (image card)
                ──► ←, [tabs]                         (← goes up one folder first)

Group Search ──► Character editor / Lore editor       (a document result)
             ──► Image viewer                         (an image result)
             ──► Group Workspace, opened in that folder (a folder result)
             ──► ←

Character editor ──► ←                                (also after Save; asks first if changes are unsaved)
Lore editor      ──► ←                                (also after Save; asks first if changes are unsaved)
Image viewer     ──► ←

GM Session screen ──► Dice Roller                     (🎲; rolls saved to the group)
                  ──► Soundboard (playback) or Soundboard list (🎵 in the top bar, as on Home)
                  ──► ←, [tabs]
                  (a group document opens in a reader inside the same screen)

Player Session screen ──► Dice Roller                 (Roll on a stat; modifier preset, roll saved)
                      ──► Group Workspace             (📁, after saving)
                      ──► ←, [tabs]                   (after saving)

Dice Roller ──► ←                                     (✕)

Soundboard list ──► Soundboard (playback)             (tap a board)
                ──► Soundboard editor                 (✏️ on a board, or ＋ / New soundboard)
                ──► ←, [tabs]

Soundboard (playback) ──► Soundboard editor           (Edit soundboard)
                      ──► Soundboard list             (list icon in the top bar)
                      ──► ←, [tabs]

Soundboard editor ──► ← (the list or the playback)    (Save soundboard, or ←)
                  ──► [tabs]                          (asks before discarding changes)

Map ──► [tabs]                                        (the only way out of the Map)
    (View game details, Join group, the "joined" popup and the ? help are popups or sheets
     over the Map; none of them opens another screen)
```

**Getting to a game session from the Map**

You can find and join a game from the Map, but the Map never opens a group or its game: you reach the session through Campaigns.

```
Map ──► tap a pin ──► game card ──► View game details ──► details popup
    ──► Join group ──► "Your next chapter awaits." popup
          ("You've joined <group>. Find the group in Campaigns and get ready for
            your session with GM <name>.")
    ──► Back to map ──► Campaigns tab ──► Play on the group's card ──► Player Session screen
```

- After joining you are a **player**, so Play opens the Player Session screen. It shows "No character is available." until you create or share a character sheet in the group workspace.
- For a group you are **already in** (a "YOUR GROUP" pin), the popup has no Join button: go straight to the Campaigns tab, then Play (Player or GM screen, depending on your role).

**From Home** the route also goes through Campaigns: Home ──► Campaigns (the tab, or **Manage** on a Recent groups card) ──► Play. The Upcoming sessions cards do nothing when tapped.

### Bottom navigation bar (shared)

Most screens have a bar with four tabs at the bottom:

| Tab | Icon | Goes to |
|---|---|---|
| **Home** | house | Back to the Home screen (it clears the screens stacked above it) |
| **Campaigns** | open book | Campaigns list |
| **Files** | folder | Personal space |
| **Map** | map | Nearby-games map |

The tab that belongs to the current screen is highlighted. Tapping **Campaigns**, **Files** or **Map** always opens a fresh copy of that tab directly on top of Home, even when you are already on it: the back stack is always Home, or Home → tab. So tapping **Files** inside a folder takes you back to the root of your personal space.

Some screens highlight a tab they are not the main page of: Notifications, the Soundboard list, the Soundboard, its editor, Plan session, the game screens and the group workspace highlight **Campaigns**, and Profile highlights **Home**. The Dice Roller and the Image viewer have no bottom bar.

### Top bar (shared)

- **← back arrow** returns to the previous screen. Inside a folder it first goes up one folder.
- The **offline banner** appears under the top bar whenever the device is offline.
- 👤 **Profile button** (round avatar, top left on Home and Campaigns) shows **your profile picture** (or a default avatar) and opens **Profile**.

---

## 3. Screens in detail

### 3.1 Sign In

It shows the logo, "Your next chapter awaits", "Welcome back, adventurer." and "Sign in to continue your story."

| Element | What happens |
|---|---|
| **Email address** field | Type your email. An error such as "Enter a valid email address." appears under the field if the format is wrong. |
| **Password** field | Type your password. It is hidden by default. |
| **👁 eye icon** (in the password field) | Shows or hides the password. |
| **Sign In →** | Checks the fields and signs in. A spinner replaces the label while it loads, and all fields and buttons are locked. On success → **Home**. On failure an error appears (e.g. "The email or password is incorrect.", "No account exists for this email address."). |
| **Sign in with Google** | Opens the Android Google account picker. On success → **Home**. Possible errors: "No available Google account was found.", "Google sign-in failed. Please try again." |
| **"New to the realm? Sign up"** | Clears any errors and opens **Sign Up**. |

After signing in, Sign In is removed from the back stack, so pressing back on Home does not return to it.

---

### 3.2 Sign Up

It shows "Welcome new adventurer." and "Sign up to start your adventure".

| Element | What happens |
|---|---|
| **Username** | Required, **3 to 30 characters** (spaces around it ignored). Errors: "Enter a username.", "The username needs at least 3 characters.", "The username holds at most 30 characters." |
| **Email address** | Must be a valid email. |
| **Password** | At least **6 characters** ("Password must be at least 6 characters."). The eye icon shows or hides it. |
| **Register →** | Creates the account. A spinner shows while it works. On success → **Home**. If the email is taken → "An account with this email address already exists." |
| **"Already have an account? Log in"** | Returns to **Sign In** and clears errors. The Android back button does the same thing. |

---

### 3.3 Home

The hub after login. The top bar shows "JDRNexus".

**Top bar**

| Element | What happens |
|---|---|
| 👤 **Profile** (top left) | Shows your profile picture and opens **Profile**. |
| 🔔 **Notification bell** (top right) | Opens **Notifications**. A badge shows how many are unread ("9+" above 9), and the bell icon is filled when something is unread. |
| **Log out** (top right) | Signs you out → **Sign In**. While it works, the button, the tabs and the tools are disabled so you cannot tap twice. If changes you made offline have **not reached the server yet**, a dialog asks first: "**Sign out?** Changes made offline will be lost…". **Sign out anyway** signs you out and those changes are lost. **Cancel** keeps you signed in. |

**Sections** (portrait: one scrolling column; landscape: Upcoming sessions on the left, Near you and Recent groups in the middle, the tools on the right)

| Section | What it shows |
|---|---|
| **Upcoming sessions** | The next planned session of your groups, soonest first, **at most 3**. Each card shows the group's **cover** (chosen by the GM, else a default picture) with your role, the group name, the date and time, and the place. With several cards the row can be swiped (the next card peeks out). The cards do nothing when tapped. Other states: "Loading your sessions…", "No session planned", "Couldn't load upcoming sessions". |
| **Adventures near you** | Up to **3 open adventures within 10 km** (public sessions with at least one free seat, your own groups' included), closest first, each with its title, "GM <name>" and "x km from you". Home never asks for location access itself. Other states: "Allow location access to see nearby adventures." (the Map asks for it), "Connect to see nearby adventures." (offline), "No adventures within 10 km", "Couldn't get your location" / "Couldn't load adventures near you" + **Retry**. A **See more** chip (map icon) under the section, in every state, opens the **Map**. |
| **Recent groups** | Up to 3 groups you opened recently (with Play or Enter workspace on Campaigns, or Manage here), newest first, then your other groups in Campaigns order. Each row shows the name, your role and a **Manage** button, which opens Campaigns scrolled to that group's card with a fading gold border; from there **Play** opens the game session. The phone remembers the last 10 groups opened per account, and skips groups you have left. A placeholder shows while it loads. |

- If you are in **no group**, Upcoming sessions (and Recent groups) are replaced by a card: "You're not in any group yet. Join or create one in Campaigns." + **Go to Campaigns**.
- If your groups **could not be loaded**, they are replaced by "Couldn't load your groups. Check your connection, then try again." + **Retry**.
- Near you and the tools are always shown.

**Tool bar** (a fixed row at the bottom in portrait, a column on the right in landscape)

| Button | What happens |
|---|---|
| 🎲 **Dice** | Opens the **Dice Roller** (rolls are not saved anywhere). |
| 🎵 **Soundboard** | Opens the soundboard you last opened since signing in (still playing), or the **Soundboard list** if none. |

The personal space is opened with the **Files** tab of the bottom bar.

---

### 3.4 Profile

Opens from the 👤 button on Home or Campaigns. Top bar: "Profile" with ←.

| Element | What happens |
|---|---|
| **Profile picture** | Tap it to pick a new image from the gallery (images only). It is compressed and uploaded. Without a picture, a default avatar is shown. |
| Username / description | Shown as text, or "No username" / "No description" when empty. |
| Stats | **Campaigns created**, **Groups joined**, **Files created**. |
| **Edit profile** | Turns the **Username** ("Choose a username") and **Description** ("Tell other players about yourself") into editable fields. |
| **Save** / **Cancel** (while editing) | Save stores the changes. Cancel drops them, and so does the Android back button. |
| Leaving while saving | If you go back or tap a tab while the profile or picture is still saving, a dialog asks "**Leave while saving?**" with **Leave anyway** (the change may be lost) or **Stay**. |
| Load error | Message + **Retry**. |

---

### 3.5 Notifications

Opens from the bell on Home or on Campaigns.

| Element | What happens |
|---|---|
| Notification list | Group invitations, membership changes, campaign updates, "**New player**" (sent to the GM: "<player> joined <group>.", or "A new player joined <group>." when the player has no name) and **session reminders** (with a calendar icon), each with how long ago it arrived ("Just now", …). Unread items are marked **Unread**. |
| **Tap a notification** | Marks it as read and opens what it is about. An **invitation** opens **Campaigns** (where you join with the code). A **membership change**, **campaign update**, **New player** or **session reminder** opens that group's **Group Workspace**. |
| **Mark as read** (on a row) | Marks only that notification as read. |
| **Mark all as read** icon (top bar, disabled when nothing is unread) | Asks "Mark all notifications as read?" → **Mark all** / **Cancel**. |
| ← | Back. |

States: "Loading notifications…", "No notifications yet" (empty), "Couldn't load your notifications." + **Retry**, "Sign in to see your notifications.". A failed action shows a snackbar with **Dismiss**.

**New player:** when a player joins a group with an invitation code, its GM gets "New player" in the bell. The player who joined gets nothing. If the notification cannot be saved, the join still succeeds.

**Session reminders**

- **One hour before** a group's next session, every member gets an Android notification, "**Session reminder**": "<group> starts at <time>, at <place>." (channel "Session reminders"). Tapping it opens the group's workspace. A session less than an hour away is reminded at once.
- The same reminder is added to the **bell**, even if you refused notifications, and only once if you use two phones. Offline, it waits on the phone until the connection is back.
- Reminders follow sessions that are planned, moved or cancelled, and groups you join or leave: live while the app is open, and every 6 hours in the background when the phone is online. Signing out cancels them; another account on the phone gets its own.
- On **Android 13+**, the app asks for the notification permission the first time Campaigns shows a group with a planned session, at most once per launch. Refusing changes nothing else: the phone notification is simply not shown.

---

### 3.6 Files: Personal Space

Your private files. The title is "Personal Space", or the name of the folder you are in. Below it you see a breadcrumb such as `My Space / Folder A`, the folder name and an "**N items**" count.

**Item cards**

| Card | Icon | Tap |
|---|---|---|
| **FOLDER** | 📁 + › | Opens the folder. The breadcrumb and title update. |
| **CHARACTER** | 👤 | Opens the **Character editor**. |
| **TEXT** (lore) | 📖 | Opens the **Lore editor**. A preview of the content appears under the name. |
| **IMAGE** | 🖼 | Opens the **Image viewer**. |
| ✏️ on a folder or image card | | Opens the rename dialog. Type a name → **Save**, or **Cancel**. A blank name shows an error. Renaming an image keeps its picture, folder and groups. |
| ✏️ on a character or lore card | | Opens its editor. |
| 🗑 on any card | | Deletes the item, after a confirmation (below). Group roots have no buttons. |

**Names:** file and folder names are limited to **50 characters**, with an "n/50" counter under every name field (new folder, rename, image name, character name, lore title). Longer names saved earlier are kept. A name too long for its card ends with "…".

**Delete**

- File cards carry ✏️ and 🗑 under their name and are as tall as folder cards. The buttons are disabled while a rename or a delete runs.
- 🗑 opens "**Delete <name>?**":
  - not shared: "Are you sure you want to delete this? This file is not shared with any group."
  - shared: "Are you sure you want to delete this? This file is shared with: <groups>. Deleting it will immediately unshare it from these groups."
  - a folder says "This folder" instead, and adds "Everything it contains will also be deleted and unshared from its groups. Items that other members added to it stay in their groups."
  - while the groups load: "Checking the groups this is shared with…", and Delete is disabled.
- **Delete** / **Cancel**. Errors are shown in the dialog.
- Deleting **needs a connection**, even for an unshared file: offline the dialog says "You can delete this once you are back online.", with the "Needs a connection" hint, and Delete is disabled. Deleting an item also deletes the pictures of its images.

**Top bar & buttons**

| Element | What happens |
|---|---|
| **←** / Android back | Inside a folder: goes **up one folder**. At the root: leaves the screen. |
| ⇅ **Sort files** | Opens a menu: **Name**, **Name, folders first**, **Type** (the default: folders, then lore, then characters, then images). The checked order stays the same across folders. |
| 🔍 **Search** | Opens **Search** for your personal files. |
| **＋ button** (bottom right) | Opens a small menu: |
| &nbsp;&nbsp;**New folder** | Dialog: type a **Folder name** → **Create** (makes the folder in the current folder) or **Cancel**. An empty name → "Folder name cannot be empty." |
| &nbsp;&nbsp;**New character sheet** | Creates a character sheet called **"New character"** in the current folder and opens the **Character editor**. |
| &nbsp;&nbsp;**New lore sheet** | Creates a lore sheet called **"New lore"** in the current folder and opens the **Lore editor**. |
| &nbsp;&nbsp;**New image** | Opens the Android photo picker. After you pick a picture, a dialog asks for its name, then it is uploaded into the current folder. See "Image uploads" below. |

**Image uploads** (same in the Group Workspace)

- After the pick, "**Name the image**" asks for a **Name**: filled with the file name when Android gives one, empty when it only gives a number. **Upload** uploads it (as "Image" if the name is left blank); it is disabled offline, with the "Needs a connection" hint. **Cancel** or ✕ uploads nothing. The dialog and what you typed survive a rotation.

- A bar shows "Uploading image… N%" while it runs. A second upload cannot start meanwhile.
- Only **JPEG, PNG and WebP** pictures of **10 MB or less**. Errors appear in a snackbar: "This image is over 10 MB.", "Only JPEG, PNG and WebP images can be added.", "The upload failed: check your connection and try again.", …
- Leaving the screen during an upload (back at the root, or a tab) asks "**Leave during the upload?**" → **Leave anyway** cancels it, **Stay** keeps it. Opening a file keeps the upload running.

**States**

- Loading → spinner.
- Empty → "Your personal space is empty." / "This folder is empty."
- Error → message + **Retry** (reloads the folder).
- Signed out → "Sign in to view your files." (the ＋ button is hidden).

Works **offline**: folders and sheets you create or edit while offline sync later.

---

### 3.7 Search (personal or group)

The same screen opens from Personal Space (it searches your files) and from a Group Workspace (it searches that group's files, with the same visibility rules as the workspace).

| Element | What happens |
|---|---|
| **Search field** (top bar) | Gets focus and the keyboard opens automatically. Results update **as you type** (after a 250 ms pause). It matches **folders, character sheets, lore notes and images** by name, ignoring case. Ranking: exact match first, then names that start with the query, then names with a word that starts with it, then the rest. |
| **✕** in the field | Clears the query. |
| Keyboard **Search** key | Closes the keyboard. |
| **Result card** | The same card as in the workspaces (type icon and label, name, › on folders), with **the folder path** where it lives under the name ("Personal Space", or the group's name, if it is at the root). It has no ✏️ / 🗑 buttons. |
| Tap a **document** | Opens the matching editor, or the **Image viewer** for an image. |
| Tap a **folder** | Goes back to the Personal Space or Group Workspace **opened inside that folder**, with the full breadcrumb, so ← walks back up through its parent folders. |
| **←** | Back. |

Messages: "Enter a document name to search.", "No matching documents found.", "Search could not be completed. Please try again." with **Retry**, "You do not have access to search this workspace.", "Sign in to search documents."

---

### 3.8 Character editor ("CHARACTER SHEET")

Opens when you tap a character card or create a new character.

| Section | Elements & behaviour |
|---|---|
| **Character name** | Editable text, up to 50 characters (with a counter). |
| **Current HP / Max HP** | Number fields. What you type is kept as typed while you edit. Errors: "Current HP must be a non-negative number.", "Maximum HP must be a non-negative number.", "Current HP cannot exceed maximum HP." |
| **Stats** (*N stats*) | One row per stat: **Stat name** + **Value** (decimal) + **✕** to remove it. Errors show while you type: "Stat name cannot be empty.", "Stat value must be a finite number." (a wrong value goes back to the last valid one when you leave the field). |
| **Add stat** | Adds an empty stat row at the end, scrolls to it and puts the cursor in its name. If the last row is still empty, it goes to that row instead of adding another. |
| **Actions** (*N actions*) | One card per action: **Action** name, **Description** (multi-line), **✕** to remove it. An empty name → "Action name cannot be empty." |
| **Add action** | Adds an empty action card the same way. |
| Empty rows | A stat or action left completely empty shows no error, is not saved and does not count as an unsaved change. A row with a value but no name blocks Save. |
| **Save** | Saves the sheet. The button shows a spinner while saving, then **"Saved"**, and the screen closes (back to where you came from). |
| **←** / Android back | With no unsaved change, leaves at once. With unsaved changes (the sheet differs from its last saved version), asks "**Discard changes?** Your unsaved changes to this sheet will be lost." → **Discard** (leaves without saving) / **Keep editing**. Back is ignored while a save runs. |

**Read-only mode:** when the file was opened from a group workspace and you are **not its owner**, every field and button is disabled (you can only view it). Saving would give "You cannot edit a file you do not own."

---

### 3.9 Lore editor ("LORE NOTE")

Opens when you tap a lore card or create a new lore sheet (from the personal space or the group workspace).

| Element | What happens |
|---|---|
| **Lore title** | Editable title of the note, up to 50 characters (with a counter). |
| **Sections** (*N sections*) | One card per section: **Section title** + **Content** (multi-line) + **✕** to delete. An empty title → "Section title cannot be empty." under the field. |
| **New section** box | **Section title** + **Content** → **Confirm new section**. A blank title shows the same error instead of adding the section. The fields then reset. |
| **Save** | Saves → "Saved" → the screen closes. What you typed is kept while it saves. |
| **←** / Android back | Like the Character editor: with unsaved changes (a new section typed but not added counts too), asks "**Discard changes?** Your unsaved changes to this lore note will be lost." → **Discard** / **Keep editing**; otherwise leaves at once. Back is ignored while a save runs. |

The same read-only rule applies as for characters.

---

### 3.10 Image viewer

Opens when you tap an **IMAGE** card in the personal space or a group workspace. The top bar shows the image's name and ←.

- The picture is fitted to the screen. **Pinch** to zoom (1× to 5×) around your fingers and **drag** to move it; its edges never enter the screen. Rotating the phone fits it again.
- A spinner shows while it loads.
- Errors + **Retry**: "This image no longer exists.", "You can no longer see this image.", "The image could not be loaded: check your connection and try again.", "The image could not be loaded."

---

### 3.11 Campaigns (group list)

The list of the campaign groups you belong to. The top bar shows the title "JDRNexus" plus:

| Element | What happens |
|---|---|
| 👤 **Profile** (top left) | Shows your profile picture and opens **Profile**. |
| **? Help** | Opens a **help sheet** of 5 swipeable pages (Campaigns / Roles and invitations / Workspace and play / Manage the group / Plan the next session) with illustrations; the last two outline the button they explain on an example card. Use **Next** to move on and **Got it** on the last page to close it. You can also swipe the sheet down to close it. **It opens by itself the first time each account visits Campaigns** (remembered per account, on this phone). After you close it, it only opens again when you tap ?. |
| 🔔 **Notifications** | Opens **Notifications**, with the same unread badge as Home's bell. ← returns to Campaigns. |

**Main content**

| Element | What happens |
|---|---|
| "Your groups" heading | Shows "*N groups · Your next chapter, together.*" |
| **＋ Create a new group** | Opens the **Create a group** dialog. Disabled offline. |
| **→ Join a group** | Opens the **Join a group** dialog. Disabled offline. |
| "Needs a connection" hint | Shown under these buttons while offline. |
| Success banner | After you create a group: "*<name> was created.*" with **Dismiss**. |
| Empty state | "Your party awaits" + **Create your first group**, which opens the same dialog. |
| Error state | "Couldn't load groups" + **Retry loading**. It never shows Firebase's raw error message. |
| Notification permission | On Android 13+, the first time the list shows a group with a planned session, Android asks whether JDRNexus may send notifications (for session reminders). |

**Group card** (one per group)

- A banner: the group's **cover** if the GM chose one (fading into the card at its bottom), else a coloured banner with the group's initial. Then a role badge (**GameMaster** ⚙ / **Player** 👤), "Your group", the group name, and "*N members*".
- An ⓘ (**Group details**) next to "N members" opens a popup with the group's name and "About the adventure": its description, or "The Game Master hasn't written a description yet." It closes with ✕, back or a tap outside.
- When the group has a planned session, every member sees "**Next session:** <date and time> · <place>".
- **▶ Play** opens the **game session**: the GM screen if you are the GameMaster, the Player screen otherwise.
- **Enter workspace →** opens the **Group Workspace**.
- **⚙ Manage group** *(GM)* or **👥 See group members** *(player)* opens the **Manage group / Group members** screen.
- *(GM only)* **👤+ Invite** opens the **Invite players** dialog. Disabled offline.
- *(GM only)* 📅 **Plan session** (or **Edit session** once one is planned) opens **Plan session**.

**Create a group dialog**

- Says "Gather your party. You'll be the GameMaster of this new group."
- **Group name** field (required, at most **50 characters**, with an "n/50" counter). If you empty it → "A group name is required."
- **Description · Optional** field ("What is your campaign about?"), up to 500 characters, with a counter. The dialog scrolls on short screens.
- **＋ Create group** (disabled while the name is empty or while offline) creates the group, closes the dialog and shows the success banner. If it fails, the button becomes **Retry creation** and the name is kept.
- **Cancel** / **✕** close the dialog. They are disabled while the group is being created.

**Invite players dialog (GM)**

- Shows "Share this code with the players of <group>." and the **INVITATION CODE**: **6** letters and digits, with no confusing characters such as O/0 or I/1. The group name can take 2 lines.
- **Copy** copies the code to the clipboard.
- **Share** opens the Android share sheet with the text "*Join my JDRNexus group with code XXXXXX*".
- **Regenerate code** asks "**Regenerate this code?** The current code will stop working…". **Regenerate** makes a new code and **Cancel** keeps the old one. It needs a connection.
- **Try again** appears if the code failed to load.

**Join a group dialog**

- "Enter the code your GameMaster shared with you."
- **Invitation code** field. Input is automatically turned into uppercase letters and digits. Codes of **6 to 8** characters are accepted (older groups still have 8-character codes).
- **Join group** (enabled once you type something and while online) joins the group. The button shows "Joining…" while it works, and the dialog closes on success.
- Errors: "Codes are 6 to 8 letters and numbers.", "This code doesn't exist or has been replaced.", "You're already in this group.", "Needs a connection", or a network error ("Something went wrong. You may already have joined: check your groups list before trying again.").
- **Cancel** closes the dialog.

---

### 3.12 Plan session (GM)

Opens from **Plan session** / **Edit session** on a group card. The title is "Plan session" or "Edit session".

| Element | What happens |
|---|---|
| **Date** / **Time** | Tap to open the date picker / time picker (**OK** / **Cancel**). |
| **Place (address or city)** | The name players see. Without a picked point, it is looked up when you save, to place the session on the Map. Typing a different name drops a picked point. |
| **Pick on map** (next to the place) | Needs a place name first ("Type the place's name first."); disabled offline and while saving. Opens "**Pick the place**", a full-screen map with a pin in the centre: "Move the map to put the pin on the place." Move the map or tap a point, then **Use this place**; **Cancel** or ← keeps the previous place. It opens on the session's point, else on Switzerland, and moves to your position if location access is already allowed (it never asks). Then the field says "Placed on the map" and the button "Change on map"; the name is no longer looked up. |
| **Free seats** | Digits only. |
| **Show on the map** switch | Off by default. On: "Every signed-in user can see this session on the Map." |
| **Save session** | Checks the form, saves the session and closes the screen. Disabled offline. |
| **Cancel session** (only for a planned session) | Asks "**Cancel this session?** Your players will no longer see it, and it leaves the Map." → **Cancel session** / **Keep it**. |
| ← / Android back / a tab | With unsaved changes, asks "**Discard changes?** Your unsaved changes to this session will be lost." → **Discard** (leaves, to the tapped tab if any) / **Keep editing**. Otherwise leaves at once. |

Errors: "Choose a date.", "Choose a time.", "The session must start in the future.", "Enter a place.", "This place could not be found.", "Address search isn't available on this phone. Use Pick on map." (on phones without address search), "Enter the number of free seats.", "Couldn't save the session. Try again.", "Couldn't load the session." + **Retry**, … While a save or a cancel runs, every control is disabled and leaving is ignored.

---

### 3.13 Manage group (GM) / Group members (player)

Opens from **Manage group** or **See group members** on a group card. The title is "Manage group" for the GM and "Group members" for a player.

| Element | What happens |
|---|---|
| Group name + "*N members*" | Header. A long name takes at most 2 lines; member names take one, ending with "…". |
| **Choose cover** *(GM only)* | Shows the current cover (or the default picture) and opens "**Group cover**": "Shown on Home's upcoming session card. Choose one of the group's images that players can see." It lists the group's visible images (thumbnail, name, ✓ on the current one) and **Remove cover**. Tapping one saves it and closes the picker. "No cover yet: the default picture is shown." / "The group's files have no image that players can see. Add one there first." Error: "Couldn't save the cover. Try again.". An image later hidden, removed or deleted stops being shown as the cover. |
| **Member cards** | One per member, with their **profile picture** (or a default avatar), their **username** and a **GameMaster / Player** badge. The GM is listed first. A member without a username shows as "Member" + the start of their user ID. |
| **Remove** *(GM only, on each player)* | Asks "**Remove this player?** <name> will lose access to the group and its workspace." → **Remove** / **Cancel**. The player's shared documents leave the group. |
| **Delete group** *(GM only)* | Asks "**Delete "<group>"?** The group, its workspace and its invitation code will be deleted for every member. Personal files are kept. This cannot be undone." **Delete group** deletes it and returns to **Campaigns**. **Cancel** keeps it. |
| **Edit description** *(GM only)* | A dialog with the current description (max 500 characters, with a counter) → **Save** / **Cancel**. The buttons are disabled while it saves; a failure keeps the dialog open with "Couldn't save the description. Try again.". Saving also updates the group's public Map listing. |
| **Leave group** *(player only)* | A red button where the GM has "Delete group". Asks "**Leave "<group>"?** You will lose access to the group and its workspace. Your documents shared with the group leave it and stay in your personal files." Once confirmed → **Campaigns**. Error: "Couldn't leave the group. Try again." (you stay). The GM cannot leave. |
| ← | Back. |

Every action is disabled offline, with the "Needs a connection" line. If the connection drops after a removal, a deletion or a departure was already saved on the phone, it says "The connection was lost. The change is saved on this device and will finish once you are back online." (shown in normal text, as it is not a failure); the change finishes when the connection returns. Errors: "Couldn't load the group." + **Retry**, "Couldn't remove the player. Try again.", "Couldn't delete the group. Try again.", "Too many shared documents to update at once. Remove some of them from the group, then try again. Nothing was changed."

---

### 3.14 Group Workspace

The files a campaign group shares. **Online only.**

**Top bar and summary** (the shared top bar, like the other screens)

| Element | What happens |
|---|---|
| Title | The group's name at the root, or the name of the open folder. |
| **←** | Up one folder, or leaves the workspace when you are at the root. During an image upload, it asks first. |
| ⇅ **Sort files** | Same menu as in the personal space (Name / Name, folders first / Type). |
| 🔍 | Opens **Search** scoped to this group. |
| Summary row: role chip | **GAME MASTER** or **PLAYER**. |
| Summary row: "*N items · Shared group workspace*" | Item count. |
| "Needs a connection" hint | Shown while offline, when every action below is disabled. |

**Item cards**

| Item | Tap | Action icons |
|---|---|---|
| **FOLDER** | Opens the folder | ✏️ / 🗑 / 👁 (see below) |
| **CHARACTER** | Opens the character editor (read-only if you are not the owner). The card shows "HP: x / y". | same |
| **TEXT** (lore) | Opens the lore editor (read-only if you are not the owner) | same |
| **IMAGE** | Opens the **Image viewer** | same |

Who sees which icon (all of them are disabled offline):

- ✏️ **Edit** (owner only) opens **Edit folder / Edit file**: change the **Name** → **Save** / **Cancel**. For a character, this renames the character sheet itself.
- 🗑 **Remove** (owner **or** GM) asks "*Remove from workspace?*" with the note that the personal file stays with its owner. **Remove** unshares it and **Cancel** keeps it.
- 👁 **Hide / Show** (owner or GM) toggles visibility. A **hidden** item is seen only by its owner and the GM.

**＋ button (bottom right, hidden while offline)**

Tap it to expand two choices:

- **Create** opens "Create an item in the current workspace". Under "Choose what you want to create." a hint says "ⓘ Also added to the root of your Files." and "Tip: create it in a Files folder, then add it here with Share.": an item created here is also yours in your personal space.
  - **Folder**: a **New folder** dialog → type a **Folder name** → **Create** / **Cancel**.
  - **Character**: creates a "New character" sheet in the group and opens the **Character editor**.
  - **Image**: opens the photo picker and uploads the picture into the current group folder (same rules as in 3.6).
  - **Lore**: creates a "New lore" sheet in the group and opens the **Lore editor**.
  - **Cancel**.
- **Share** opens "**Share an item to the group**": a list of your personal files. **Tap one** to share it into the current group folder, and the dialog closes. "No personal items available to share." when there is nothing to share. **Done** closes the dialog.

A "Saving workspace changes…" indicator shows while an action is running. Errors show in a snackbar at the bottom. If the connection drops while a dialog is open, the dialog shows "Needs a connection" and its confirm button turns off.

Empty: "No files yet. Add files to share them with the group."

---

### 3.15 Game session: Game Master

Opens from **Play** on a group where you are the GM. Top bar: "Campaign · Game Master". Below it you see the group name in large type.

| Element | What happens |
|---|---|
| **Start game** | Marks the session as started (saved online). It then turns into a "**Game in progress**" pill. Disabled offline. |
| 🎲 **round button** (bottom right) | Opens the **Dice Roller** for the group: rolls are saved to the Activity Feed. |
| 🎵 **Soundboard** (top bar) | Opens the soundboard you last opened since signing in (still playing), or the **Soundboard list**. |
| **✕ on each section card** | **Hides** that section. Hidden sections appear in a "**Hidden Sections**" row at the top as **+ Section name** chips. Tap a chip to bring the section back. This survives screen rotation. |

Every change to the session is disabled offline, with the "Needs a connection" line; reading it stays possible.

**Sections**

1. **Combat Live** (*Round N*)
   - Status label **ACTIVE / INACTIVE**.
   - The combatants are listed in **turn order**: highest initiative first; on a tie, whoever was added first. The combatant whose turn it is is highlighted ("Current turn").
   - **Add combatant** (active or not) opens a dialog listing the group's character sheets:
     - **Player characters**: the players' sheets. A sheet already in the combat cannot be picked again.
     - **Enemies (your sheets)**: your own sheets, copied as enemies. They can be added any number of times.
     - Type an **Initiative** (a whole number, possibly negative; else "Type a whole number.") → **Add** / **Cancel**.
     - Without any sheet: "This group has no character sheet yet. Share or create sheets in the group workspace to add them to the combat."
   - Each row shows the initiative and the name, a button to **change the initiative** (dialog → **Save** / **Cancel**) and **✕** to remove the combatant. Enemies also show their HP "/ max HP" with **− / +** (−1 / +1 HP). Player characters show only their name and initiative.
   - **▶ Start** (when inactive) starts combat at round 1.
   - **Next turn** (when active) passes the turn to the next combatant. After the last one, the round goes up by one. It is disabled while the previous turn is being saved.
   - **⏹ End combat** (when active). The combatants stay listed for the next combat.
   - **Start** and **End combat** are disabled while they are being saved, so a double tap does nothing.
   - Empty: "No combatants yet. Add them from the group's character sheets."
2. **Activity Feed**: the group's dice rolls, newest first, at most 8, such as "*Mira · Rolled 3D6 with modifier 3 (14)*" ("D20" for a roll with advantage or disadvantage; "Unknown Player" for a player without a name). Empty: "No rolls yet." Error: "Could not load the group's rolls."
3. **NPCs**: a list of non-player characters. **Tap one** to open a dialog with its information, then **Close**. Empty: "No NPCs available."
4. **Group documents**: the group's lore and character sheets, hidden ones included, each with its type ("Lore sheet" / "Character sheet") and a **Hidden** mark when players cannot see it. **Tap one** to read it full screen, read-only (a lore's sections, or a character's HP, stats and actions); ← returns to the same place in the list. Empty: "No lore or character sheets in this group." Error: "Unable to load the group's documents." + **Retry**.

Loading: "Loading campaign data…". Error: message + **Retry**.

---

### 3.16 Game session: Player

Opens from **Play** on a group where you are a player. It shows **your character** in that group: the first readable character sheet you own anywhere in the group workspace (hidden files and the content of hidden folders are skipped).

| Element | What happens |
|---|---|
| Top bar | The campaign's name, **←** and a labelled 📁 **Workspace** button. |
| **←** | Leaves. Unsaved changes are **saved first** (see below). |
| 📁 **Workspace** | Opens the group's workspace. Saves pending changes first. |
| **Turn banner** | When the GM's combat gives the turn to your character: "**It's your turn**" and "Round N", kept above the sheet. |
| **Vitality** | The character name, the **Current HP** field with "/ N HP" (max HP), a health bar, and the **− Take damage** (−1 HP) and **+ Heal** (+1 HP, up to the max) buttons. Type a whole number in the field, else "Enter a whole number.". |
| **Statistics** | One tile per stat, with its value and a **Roll +M** button. It opens the **Dice Roller** with the stat's modifier already set (the value rounded down, kept within −20…+20), and the roll is saved to the group's Activity Feed. |
| **Actions** | One read-only card per action: name and description. |
| **Save Changes** | Saves your HP. It shows "Saving changes…" while it works, then "Changes saved." |
| **Activity Feed** | At the bottom, the same feed as the GM's (last 8 rolls). |

The layout follows the Figma mockups, in portrait and in landscape.

**Leaving with unsaved changes:** any way out of the screen (←, a bottom tab, the workspace icon) tries to save first. If the save fails, a dialog "**Changes could not be saved**" offers **Leave anyway** (your edits are lost) or **Stay**.

If you have no character in the group → "No character is available." Create one from the Group Workspace (**＋ → Create → Character**).


---

### 3.17 Dice Roller

Opens from Home (🎲 Dice), from the GM screen or from a stat on the player screen. The rolls happen **on the device**. From Home they are not saved anywhere and work offline. From a game screen they are **saved to the group's Activity Feed**, and the save fails while offline.

| Element | What happens |
|---|---|
| **Dice Roller** title + **✕** | ✕ closes the screen. |
| Selected die + **Range: min – max** pill | Shows the die you picked and the possible totals (with the count and the modifier included). |
| **3D die** in the centre | Animates while it rolls and then shows the die that decides the roll. The critical glow shows only when a single die decides it. |
| Result text | "Tap Roll to throw your D20" → "Rolling your D20…" → each die's value ("Dice: 4, 6, 1", or "Advantage: 7 and 15, keeps 15") above "**Total: X**". |
| **Die selector**: D4, D6, D8, D10, D12, D20 | Tap a tab to pick the die. D20 is the default. |
| **− Dice +** | How many dice to roll, **1 to 10**; the total is their sum plus the modifier. |
| **Normal / Advantage / Disadvantage** | Advantage rolls two dice and keeps the higher, Disadvantage keeps the lower. Both lock the dice count to 1. |
| **− Modifier +** | Lowers or raises the modifier added to the roll (from −20 to +20). It starts at the stat's modifier when opened from a stat. |
| **Shake to roll** switch | Shown only if the phone has an accelerometer. When on (the default), **shaking the phone rolls the die**. |
| **Roll** button | Shows what it rolls ("ROLL 2D6+3", "ROLL D20 ADV.", "ROLL D20 DIS.") and rolls it. It and every control are disabled while the animation plays ("ROLLING…"). The count and the mode survive a rotation. |
| Error banner + **Dismiss** | Appears if a roll's save fails: "Your roll was not shared: the connection was lost.", "Sign in again to share your roll with the group.", "Failed to sync roll." The roll itself stays shown. |

In landscape the controls move to a side panel and the result text goes under the die.

---

### 3.18 Soundboard

Everything is stored **on the device**, so it works offline. A soundboard keeps playing while you use other screens, until you sign out.

**Soundboard list** ("Soundboards")

Opens from the 🎵 **Soundboard** button on Home or the GM screen when no board was opened since signing in, or from the list icon on a playing board.

- "*N soundboards*", then one card per board: "SOUNDBOARD", its name, "*N playlists · N sound effects*", with ✏️ (opens the editor), 🗑 and an open arrow. **Tap a card** to open it.
- 🗑 asks "**Delete soundboard?** "<name>" and its sounds will be deleted from this device." → **Delete** / **Cancel**.
- **＋** (bottom right) opens the editor for a new soundboard.
- Empty: "No soundboard yet. Create one for each campaign or setting." + **New soundboard**. Loading spinner; error + **Retry**.

**Soundboard (playback)**

Header: "Campaign · Game Master / Soundboard", with ← and a list icon ("All soundboards") that opens the Soundboard list.

| Element | What happens |
|---|---|
| **Ambience volume** card | A slider (0–100 %) plus a **mute / unmute** button. Changes apply to the playing track at once, and the volume is saved when you lift your finger. A muted volume keeps its level. |
| **Sound effect volume** card | The same controls, for the effects. |
| **Edit soundboard** | Opens the **Soundboard editor** (below). |
| **Ambience** ("Continuous playback") | |
| &nbsp;&nbsp;Playlist tabs | Tap one to select the playlist. The one that is playing shows a playing indicator. |
| &nbsp;&nbsp;**Choose a track** dropdown | Opens the list of tracks in the playlist. Pick one to load it. "No tracks in this playlist" when it is empty. |
| &nbsp;&nbsp;**▶ / ⏸** | Plays or pauses the track. The status reads "Starting / Playing / Paused · <track>", with "elapsed / total" time. |
| &nbsp;&nbsp;**Looping** switch | Repeats the track. |
| **Sound Effects** grid ("*N sounds*", "· Swipe →" when it scrolls) | One tile per effect, each with an icon (sword, skull, …). **Tap** plays it once. Tap again while it plays to stop it. Several effects can play at the same time. |

States: a loading spinner. Empty: "No sounds yet. Add ambience tracks and sound effects in the editor." + **Edit soundboard**. Error + **Retry**. Playback errors: "This sound could not be played.", "A sound file is missing.", "The volume could not be saved."

**Soundboard editor** ("Campaign · Sound Library / Edit Soundboard")

- **Soundboard name** field (required: "Give the soundboard a name."; at most 80 characters: "At most 80 characters.").
- **Ambience**: playlist tabs, **Add playlist** (creates "New playlist"), a button that **removes the selected playlist**, a **Playlist name** field, the playlist's tracks (each with a name field, "Name required" if blank, and **✕**), and **Add track**, which opens the system file picker for an **mp3** and imports it. Add track is disabled until a playlist exists ("Add a playlist to add ambience tracks.").
- **Sound effects**: **Add sound** (mp3 picker). Each effect has a name field and **✕** to remove it. "No sound effects yet" when empty.
- **Reorder**: long-press a playlist tab and drag it; drag a track or a sound effect by its handle. With TalkBack, "Move up / Move down" (left / right for tabs) do the same.
- **Save soundboard** saves everything and returns to the screen it was opened from (the list or the board).
- Leaving with unsaved changes (← or a tab) asks "**Discard changes?** Your unsaved changes and the sounds imported since the last save will be lost." → **Discard** / **Keep editing**.
- Import errors: "Only mp3 files are supported.", "This file cannot be read as audio.", "Not enough free space on the device.", "The file can no longer be found."

---

### 3.19 Map

Finds game sessions near you, or near a city.

| Element | What happens |
|---|---|
| **Google Map** | Shows a pin for every upcoming **public** session within **50 km**, plus the **next session of each of your groups** wherever it is (in another colour, even if it is not public). Sessions that have started are hidden. Sessions at the same place get pins spread on a small circle around it (about 50 m apart), so each can be tapped once zoomed in; distances and details use the real place. Country borders are drawn. When the Map opens, it points at the session that starts first. Pinch to zoom (there are no zoom buttons). |
| **Pin** | Tap it to select the game: the pin is highlighted, the camera moves to it, and a card opens at the bottom. **Swipe the card down** (past a third of its height, or a quick flick) or tap the empty map to close it; a short drag springs back. With TalkBack, the drag handle has a "Close game card" action. |
| "You" dot | Your position, once location access is allowed. Tapping it does nothing. |
| **? Help** (in the search panel, after the filter icon) | Opens a help sheet of 4 pages: **The Map** (pins), **Search and filter**, **Game card**, **Join a group**. It opens by itself the first time each account opens the Map on this phone; **Got it** closes it. |
| **Search a city** field + 🔍 | Type a city → search. Searching (with the keyboard key or 🔍) closes the keyboard so the result is visible; tap the field to reopen it. The map recentres there and lists the games around it. Errors: "Enter a city name.", "City not found.", "Unable to search for this city. Check your connection and try again." On a phone without address search: "Address search isn't available on this phone. Move the map to the place instead." (no Retry); the Map then loads every upcoming session, so moving the map finds games anywhere, and cards show no distance. |
| **Filter icon** | Shows the **Only games with open seats** switch, which applies at once. |
| 📍 **Use device location** | Asks for location permission (if needed) and centres the map on you. If you refuse → "Location permission was denied." |
| **Game card** ("NEARBY ADVENTURE", or "YOUR GROUP" for one of your groups) | "N seats open", title, "GM <name>", **distance** ("x km from you" / "from <city>"), **date & time** ("Saturday, Oct 10 · 7:00 PM"). |
| **View game details** | Opens the **details popup** (below). |
| Status messages + **Retry** | "No public games near here.", "No games match your filters.", "Unable to load games. Check your connection and try again.", "Enable device location to find nearby games.", … |

**Details popup**

- The group's name, "<place> · x km from you", and "**About the adventure**" with the GM's description (or "The Game Master hasn't written a description yet."). For one of your groups: "You're a member of this group." It scrolls when the text is long, and closes with ✕, back or a tap outside. It also closes when the game is deselected or hidden by the filter.
- At the bottom, "Is this your kind of adventure?" and **Join group**, which stay visible while the text scrolls:
  - Join group adds you to the group **without a code** and takes one free seat. There is no confirmation step. A spinner shows while it runs, and the popup cannot be closed meanwhile.
  - It is not shown for your own groups. It says **No seats left** and is disabled when the game is full, and it is disabled offline ("Needs a connection").
  - Errors stay in the popup: "This game just filled up." (the game then shows no seats left), "This session is no longer available." (no longer listed, or already started), "Couldn't join. Try again."
- After joining, the details close and a popup "**Your next chapter awaits.**" says "You've joined <group>. Find the group in Campaigns and get ready for your session with GM <name>." Its only button is **Back to map**. The game then shows on the Map as one of your groups. To play, use the Campaigns tab, then **Play** (see the route in section 2).

---

## 4. Known limitations

| Where | What is missing |
|---|---|
| Map | No link from the Map, or from the "joined" popup, to the group or its game: go through Campaigns. |
| Map | A member who leaves or is removed does not give the seat back, so joining and leaving uses up seats. |
| Map | A player the GM removed can join again from the Map while the game is listed with a free seat. |
| Home | The Upcoming sessions cards do nothing when tapped. |
| Manage group | The GM cannot leave the group or hand it over. |
| Notifications | The "New player" notification is created by the joining player's phone, not by the server, so a modified app could send a fake one to members of its own group. |

