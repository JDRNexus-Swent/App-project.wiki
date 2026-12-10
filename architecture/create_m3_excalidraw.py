# Co-authored-by: OpenAI Codex
# Co-authored-by: Claude Opus 5.5 <noreply@anthropic.com>
"""Generates the M3 architecture diagram (jdrnexus-architecture-m3.excalidraw).

The M2 generator with the features added since M2: same Excalidraw style, same bands (screens,
ViewModels, repository interfaces, implementations, data sources), one column per feature.
Open the output on https://excalidraw.com to edit it by hand.
"""
import json
import random
from pathlib import Path

r = random.Random(42)
elements = []
INK = '#263445'


def base(t, x, y, w, h, **kwargs):
    d = dict(id=f'e{len(elements)+1}', type=t, x=x, y=y, width=w, height=h, angle=0, strokeColor=INK,
             backgroundColor='transparent', fillStyle='solid', strokeWidth=1.5, strokeStyle='solid',
             roughness=1, opacity=100, groupIds=[], frameId=None, index=None, roundness=None,
             seed=r.randrange(1, 2**30), version=1, versionNonce=r.randrange(1, 2**30), isDeleted=False,
             boundElements=[], updated=1, link=None, locked=False)
    d.update(kwargs)
    elements.append(d)
    return d


def txt(x, y, value, size=20, color=INK, width=500, align='left', group=None):
    lines = value.split('\n')
    return base('text', x, y, width, len(lines) * size * 1.3, text=value, fontSize=size, fontFamily=1,
                textAlign=align, verticalAlign='top', containerId=None, originalText=value, autoResize=True,
                lineHeight=1.3, strokeColor=color, groupIds=[group] if group else [])


# Virgil is about half as wide as it is tall: shrink a title until it fits its card.
def fit(text, width, size):
    longest = max(len(line) for line in text.split('\n'))
    while size > 13 and longest * size * 0.53 > width:
        size -= 1
    return size


TITLE, BODY = 20, 15


def card_height(title, body, w):
    ts = fit(title, w - 24, TITLE)
    return 14 + len(title.split('\n')) * ts * 1.3 + 6 + len(body.split('\n')) * BODY * 1.3 + 14


def card(x, y, w, title, body, color, planned=False):
    group = f'g{len(elements)+1}'
    h = card_height(title, body, w)
    box = base('rectangle', x, y, w, h, backgroundColor='#ffffff' if planned else color, roundness={'type': 3},
               groupIds=[group], strokeStyle='dashed' if planned else 'solid')
    ts = fit(title, w - 24, TITLE)
    txt(x + 12, y + 14, title, ts, width=w - 24, align='center', group=group)
    ty = y + 14 + len(title.split('\n')) * ts * 1.3 + 6
    txt(x + 12, ty, body, BODY, width=w - 24, align='center', group=group)
    return box


def arrow(a, b, via=None, af=.5, bf=.5, start=None, end=None, bind=True, dot=False, dashed=False):
    """Arrow from the bottom of [a] to the top of [b], through the optional [via] points."""
    start = start or [a['x'] + a['width'] * af, a['y'] + a['height'] + 6]
    finish = end or [b['x'] + b['width'] * bf, b['y'] - 6]
    pts = [start] + (via or []) + [finish]
    rel = [[x - start[0], y - start[1]] for x, y in pts]
    xs_, ys_ = [p[0] for p in pts], [p[1] for p in pts]
    kwargs = dict(points=rel, startArrowhead='dot' if dot else None, endArrowhead='arrow',
                  roundness=None if via else {'type': 2}, elbowed=False, strokeColor=INK, strokeWidth=1.5,
                  strokeStyle='dashed' if dashed else 'solid')
    if bind:
        kwargs['startBinding'] = {'elementId': a['id'], 'focus': 0, 'gap': 6, 'fixedPoint': [af, 1]}
        kwargs['endBinding'] = {'elementId': b['id'], 'focus': 0, 'gap': 6, 'fixedPoint': [bf, 0]}
    else:
        kwargs['startBinding'] = kwargs['endBinding'] = None
    e = base('arrow', *start, max(xs_) - min(xs_), max(ys_) - min(ys_), **kwargs)
    if bind:
        for node in (a, b):
            node['boundElements'].append({'id': e['id'], 'type': 'arrow'})
    return e


# --- Content: main at 055431eb (10 Dec 2026) with the pull requests merged for M3 ---------------
GREEN, LIGHT_GREEN, BLUE, LAVENDER, YELLOW = '#d9efdf', '#ecf7ef', '#dce9fa', '#e9e3f8', '#fff0cb'
COLUMNS = ['Account', 'Profile', 'Files', 'Campaign groups', 'Group workspace', 'Game sessions',
           'Soundboard', 'Map', 'Dice', 'Notifications']
A, PR, FI, CG, GW, GS, SB, MP, DI, NO = range(len(COLUMNS))
screens = [
    [('Sign in / Sign up', 'SignInScreen\nSignUpScreen'),
     ('Home', 'HomeScreen\nupcoming sessions\nadventures near you (10 km)\nrecent groups\nDice + Soundboard buttons\nbell, profile, sign out')],
    [('Profile', 'ProfileScreen\npicture, username, bio, stats')],
    [('Files & editors', 'PersonalSpaceScreen\nEditFileCharacter, EditFileLore\nImageViewerScreen'),
     ('Document search', 'DocumentSearchScreen')],
    [('Group cover image', 'the GM picks a cover,\nshown on Home\nplanned · #519', True),
     ('Campaigns', 'GameManagementScreen\nGroupManagementScreen\nPlanSessionScreen')],
    [('Group workspace', 'GroupWorkspaceScreen\nshared files of a group')],
    [('Game screens', 'GameScreenGM\nGameScreenPlayer')],
    [('Soundboard', 'SoundboardScreen\nSoundboardEditScreen')],
    [('City search', 'search box with suggestions\nplanned · #182', True),
     ('Nearby games', 'MapScreen')],
    [('Dice', 'DiceOfflineScreen\n3D die, listens to a\nShakeDetector')],
    [('Notifications', 'NotificationScreen\nbell on Home and Campaigns')],
]
viewmodels = [
    [('AuthViewModel', 'uses AuthRepository')],
    [('ProfileViewModel', 'uses ProfileRepository'),
     ('ProfilePictureViewModel', 'uses ProfileRepository')],
    [('PersonalSpaceViewModel', 'uses Workspace, Image,\nGroup repositories'),
     ('EditFileViewModel', 'uses WorkspaceRepository'),
     ('DocumentSearchViewModel', 'uses Workspace, Group\nrepositories'),
     ('ImageViewerViewModel', 'uses ImageRepository')],
    [('GameManagementViewModel', 'uses Group, PlannedSession,\nNotification repositories'),
     ('GroupManagementViewModel', 'uses GroupRepository'),
     ('PlanSessionViewModel', 'uses PlannedSession,\nMapLocation repositories')],
    [('GroupWorkspaceViewModel', 'uses Group, Workspace,\nImage repositories')],
    [('GameViewModelGMViewModel', 'uses GameSessionRepository'),
     ('GamePlayerViewModel', 'uses GameSessionRepository')],
    [('SoundboardEditViewModel', 'uses SoundboardRepository'),
     ('SoundboardViewModel', 'uses SoundboardRepository,\nSoundboardPlayer')],
    [('MapViewModel', 'uses Map, MapLocation,\nGroup repositories'),
     ('NearYouViewModel', 'for Home: adventures near you\nuses Map, MapLocation')],
    [('DiceViewModel', 'uses DiceRepository')],
    [('NotificationViewModel', 'uses NotificationRepository'),
     ('Session reminder job', 'background, no screen\nuses Notification, Group,\nPlannedSession repositories')],
]
repositories = [
    [('AuthRepository', 'sign in / up, Google,\ncurrent user')],
    [('ProfileRepository', 'profile, picture, stats')],
    [('WorkspaceRepository', 'folders, characters, lore'),
     ('ImageRepository', 'upload and show images')],
    [('GroupRepository', 'groups, members, invites,\njoin, leave; planned: cover'),
     ('PlannedSessionRepository', 'next session of a group')],
    [('ConnectivityRepository', 'online or offline\n(offline mode, 10 ViewModels)')],
    [('GameSessionRepository', 'combat, NPCs, activities')],
    [('SoundboardRepository', 'sounds of a user'),
     ('SoundboardPlayer', 'plays a sound')],
    [('MapRepository', 'map sessions'),
     ('MapLocationRepository', 'device location;\nplanned: city suggestions')],
    [('DiceRepository', 'group rolls'),
     ('ShakeDetector', 'shake events')],
    [('NotificationRepository', 'list, mark read, create;\nplanned: push token'),
     ('SessionReminderScheduler', 'schedules reminders')],
]
implementations = [
    [('AuthRepositoryFirebase', 'Firebase Auth SDK')],
    [('ProfileRepositoryFirestore', 'profiles\nStorage profilePictures/')],
    [('WorkspaceRepositoryFirestore', 'documents'),
     ('ImageRepositoryFirebase', 'Storage images/')],
    [('GroupRepositoryFirestore', 'campaign_groups, users,\ninvitations'),
     ('PlannedSessionRepositoryFirestore', 'sessions/next, map_sessions')],
    [('ConnectivityRepositoryAndroid', 'ConnectivityManager')],
    [('GameSessionRepositoryFirestore', 'gm_data, activities')],
    [('SoundboardRepositoryLocal', 'Room database'),
     ('Media3SoundboardPlayer', 'Media3 ExoPlayer')],
    [('MapRepositoryFirestore', 'map_sessions'),
     ('MapLocationRepositoryAndroid', 'LocationManager + Geocoder')],
    [('DiceRepositoryFirestore', 'dice_rolls'),
     ('AccelerometerShakeDetector', 'SensorManager listener')],
    [('NotificationRepositoryFirestore', 'notifications'),
     ('SessionReminderScheduler-\nWorkManager', 'WorkManager')],
]

# --- Layout -----------------------------------------------------------------------------------
W, GAP, X0 = 270, 16, 210
xs = [X0 + i * (W + GAP) for i in range(len(COLUMNS))]
BAND_X, BAND_W = 192, xs[-1] + W + 50 - 192
PAD, BAND_GAP, STACK_GAP = 16, 64, 10

txt(200, 12, 'JDRNexus — App architecture · M3', 36, width=1400)
txt(200, 64, 'Arrows mean “depends on” · Each ViewModel card names its main repositories · '
             'In a column with several repositories, the implementations are in the same order', 18, width=2400)

for i, (label, planned) in enumerate((('implemented', False), ('planned', True))):
    lx = 200 + i * 220
    base('rectangle', lx, 100, 34, 22, backgroundColor='#ffffff', roundness={'type': 3},
         strokeStyle='dashed' if planned else 'solid')
    txt(lx + 42, 100, label, 16, width=160)

y = 150
rows = []
bands = [('Screens', 'UI layer', screens, GREEN), ('ViewModels', 'UI state', viewmodels, LIGHT_GREEN),
         ('Repository', 'interfaces', repositories, BLUE), ('Implementations', 'Firebase / Android', implementations, LAVENDER)]
band_colors = ['#f3faf5', '#f6fbf7', '#f3f7fd', '#f7f5fd']
for (label, sub, cells, color), band_color in zip(bands, band_colors):
    heights = [sum(card_height(c[0], c[1], W) for c in cell) + STACK_GAP * max(len(cell) - 1, 0) for cell in cells]
    band_h = max(heights) + 2 * PAD
    base('rectangle', BAND_X, y, BAND_W, band_h, backgroundColor=band_color, strokeColor='#cad1da', roughness=.5,
         roundness={'type': 3})
    txt(16, y + 18, label, 24, width=170)
    txt(16, y + 52, sub, 17, width=170)
    row = []
    for x, cell in zip(xs, cells):
        cy, stack = y + PAD, []
        for c in cell:
            box = card(x, cy, W, c[0], c[1], color, planned=len(c) > 2)
            stack.append(box)
            cy += box['height'] + STACK_GAP
        row.append(stack)
    rows.append(row)
    y += band_h + BAND_GAP

# Data sources & device services
src_y = y
PUSH = ('Push notifications · planned · #287', 'a new notification triggers a Cloud Function, which sends it\n'
        'through Firebase Cloud Messaging to the phone, even with the app closed')
push_y = src_y + 16 + 124 + 24
src_h = push_y + card_height(*PUSH, xs[GS] + W - xs[CG]) + 16 - src_y
base('rectangle', BAND_X, src_y, BAND_W, src_h, backgroundColor='#fffaf0', strokeColor='#cad1da', roughness=.5,
     roundness={'type': 3})
txt(16, src_y + 18, 'Data sources', 24, width=175)
txt(16, src_y + 52, '& device services', 17, width=180)
auth_src = card(xs[A], src_y + 16, W, 'Firebase Auth', 'Email/password + Google', YELLOW)
fs_w = xs[GS] + W - xs[PR]
firestore = card(xs[PR], src_y + 16, fs_w, 'Cloud Firestore + Firebase Storage · guarded by firestore.rules and storage.rules',
                 'users · profiles · documents · invitations · map_sessions · notifications\n'
                 'campaign_groups/{id}/ dice_rolls, activities, gm_data, sessions\n'
                 'Storage: profilePictures/, images/ · Cloud Functions clean up when a group is deleted', YELLOW)
phone = card(xs[SB], src_y + 16, W, 'Phone storage + speaker', 'Room database, audio output', YELLOW)
gps = card(xs[MP], src_y + 16, W, 'GPS + Google Maps', 'location services, Maps SDK', YELLOW)
accel = card(xs[DI], src_y + 16, W, 'Accelerometer', 'device motion sensor', YELLOW)
android = card(xs[NO], src_y + 16, W, 'Android system', 'WorkManager, notifications,\nConnectivityManager', YELLOW)

push = card(xs[CG], push_y, xs[GS] + W - xs[CG], *PUSH, YELLOW, planned=True)

S, V, R, I = rows


def first(cell):
    return cell[0]


def last(cell):
    return cell[-1]


# Screens -> ViewModels, ViewModels -> repositories, repositories -> implementations (same column).
for c in range(len(COLUMNS)):
    if S[c]:
        arrow(last(S[c]), first(V[c]))
    if R[c]:
        arrow(last(V[c]), first(R[c]))
        arrow(last(R[c]), first(I[c]))

# Group workspace also uses the group and workspace repositories of the Files and Campaigns columns.
gw = last(V[GW])
lane = R[FI][0]['y'] - 30
arrow(gw, first(R[CG]), via=[[gw['x'] + W * .35, lane], [xs[CG] + W * .8, lane]], af=.35, bf=.8)
arrow(gw, first(R[FI]), via=[[gw['x'] + W * .15, lane - 14], [xs[FI] + W * .8, lane - 14]], af=.15, bf=.8)

# Implementations -> data sources: the bottom card goes straight down; a card above it starts on its
# left side (dot = start) and passes beside the card below.
mid = lambda box: box['y'] + box['height'] / 2
fs_right = xs[GS] + W
for c, src in ((A, auth_src), (PR, firestore), (FI, firestore), (CG, firestore), (GS, firestore), (SB, phone),
               (MP, gps), (DI, accel), (NO, android)):
    arrow(last(I[c]), src, bf=(xs[c] + W / 2 - src['x']) / src['width'])
for c in (FI, CG, SB):  # the upper cards that use the same source as the bottom one
    target = firestore if c in (FI, CG) else phone
    for k, box in enumerate(I[c][:-1]):
        tx = xs[c] + W * (.12 + .08 * k)
        arrow(box, target, start=[xs[c] - 6, mid(box)], dot=True,
              via=[[xs[c] - 8, mid(box)], [xs[c] - 8, target['y'] - 20], [tx, target['y'] - 20]],
              end=[tx, target['y'] - 6], bind=False)
# Map, Dice and Notifications save to Firestore from the upper card, through a lane above the sources.
for k, c in enumerate((MP, DI, NO), start=1):
    box = I[c][0]
    arrow(box, firestore, start=[xs[c] - 6, mid(box)], dot=True,
          via=[[xs[c] - 8, mid(box)], [xs[c] - 8, firestore['y'] - 8 - 14 * k],
               [fs_right - 20 * k, firestore['y'] - 8 - 14 * k]],
          end=[fs_right - 20 * k, firestore['y'] - 6], bind=False)
# Connectivity sits in the Group workspace column, above Firestore: its arrow runs right to the Android box.
conn = I[GW][0]
ly = android['y'] - 64
tx = android['x'] + W * .25
arrow(conn, android, via=[[conn['x'] + W * .5, ly], [tx, ly]], bf=.25)
# Planned push notifications: Firestore triggers the function; the push reaches the phone's notifications.
arrow(firestore, push, af=(push['x'] + push['width'] / 2 - firestore['x']) / firestore['width'], dashed=True)
py = push['y'] + push['height'] / 2
ax = android['x'] + W * .5
arrow(push, android, start=[push['x'] + push['width'] + 6, py], via=[[ax, py]],
      end=[ax, android['y'] + android['height'] + 6], bind=False, dashed=True)

doc = {'type': 'excalidraw', 'version': 2, 'source': 'https://excalidraw.com', 'elements': elements,
       'appState': {'viewBackgroundColor': '#ffffff', 'gridSize': None}, 'files': {}}
p = Path(__file__).with_name('jdrnexus-architecture-m3.excalidraw')
p.write_text(json.dumps(doc, indent=2))
ids = {e['id'] for e in elements}
assert len(ids) == len(elements)
for e in elements:
    for k in ('startBinding', 'endBinding'):
        if e.get(k):
            assert e[k]['elementId'] in ids
print(f'{p}: {len(elements)} elements, {sum(e["type"] == "arrow" for e in elements)} arrows, valid bindings')
