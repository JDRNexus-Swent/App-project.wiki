# Co-authored-by: OpenAI Codex
# Co-authored-by: Claude Opus 5.5 <noreply@anthropic.com>
"""Generates the M2 architecture diagram (jdrnexus-architecture-m2.excalidraw).

Extends the 8 October generator: same Excalidraw style, but drawn from the code on main, with one
band per layer (screens, ViewModels, repository interfaces, implementations, data sources).
Dashed boxes and arrows are the planned features (profile, notifications, soundboard).
Open the output on https://excalidraw.com to edit it by hand.
"""
import json
import random
from pathlib import Path

r = random.Random(42)
elements = []
INK, RED = '#263445', '#c92a2a'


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


STYLES = {
    'solid': {},
    'planned': dict(strokeStyle='dashed', backgroundColor='#ffffff'),
    'built': dict(strokeStyle='dotted', backgroundColor='#f1f3f5'),
    'missing': dict(strokeStyle='dashed', strokeColor=RED, backgroundColor='#fff5f5'),
    'planned-src': dict(strokeStyle='dashed'),
}
TITLE, BODY = 20, 15


def card_height(title, body, w, note=None):
    ts = fit(title, w - 24, TITLE)
    extra = len(note.split('\n')) * BODY * 1.3 if note else 0
    return 14 + len(title.split('\n')) * ts * 1.3 + 6 + len(body.split('\n')) * BODY * 1.3 + extra + 14


def card(x, y, w, title, body, color, style='solid', body_color=INK, note=None):
    group = f'g{len(elements)+1}'
    h = card_height(title, body, w, note)
    kwargs = dict(backgroundColor=color, roundness={'type': 3}, groupIds=[group])
    kwargs.update(STYLES[style])
    box = base('rectangle', x, y, w, h, **kwargs)
    ts = fit(title, w - 24, TITLE)
    title_color = RED if style == 'missing' else INK
    txt(x + 12, y + 14, title, ts, color=title_color, width=w - 24, align='center', group=group)
    ty = y + 14 + len(title.split('\n')) * ts * 1.3 + 6
    txt(x + 12, ty, body, BODY, color=body_color, width=w - 24, align='center', group=group)
    if note:
        ny = ty + len(body.split('\n')) * BODY * 1.3
        txt(x + 12, ny, note, BODY, color=RED, width=w - 24, align='center', group=group)
    return box


def arrow(a, b, via=None, af=.5, bf=.5, color=INK, start=None, end=None, bind=True, dot=False, dashed=False):
    """Arrow from the bottom of [a] to the top of [b], through the optional [via] points."""
    start = start or [a['x'] + a['width'] * af, a['y'] + a['height'] + 6]
    finish = end or [b['x'] + b['width'] * bf, b['y'] - 6]
    pts = [start] + (via or []) + [finish]
    rel = [[x - start[0], y - start[1]] for x, y in pts]
    xs_, ys_ = [p[0] for p in pts], [p[1] for p in pts]
    kwargs = dict(points=rel, startArrowhead='dot' if dot else None, endArrowhead='arrow', roundness=None if via else {'type': 2},
                  elbowed=False, strokeColor=color, strokeWidth=2 if color == RED else 1.5,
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


# --- Content, read from main (1b9e9ea, 12 Nov 2026) plus open PRs #192, #194, #241, #250, plus the planned features ------------------------
GREEN, LIGHT_GREEN, BLUE, LAVENDER, YELLOW = '#d9efdf', '#ecf7ef', '#dce9fa', '#e9e3f8', '#fff0cb'
COLUMNS = ['Account', 'Profile', 'Personal space & files', 'Campaign groups', 'Group workspace', 'Notifications',
           'Game sessions', 'Soundboard', 'Map', 'Dice']
A, PR, PS, CG, GW, NO, GS, SB, MP, DI = range(len(COLUMNS))
screens = [
    [('Sign in / Sign up / Home', 'SignInScreen\nSignUpScreen\nHomeScreen', 'solid')],
    [('Profile', 'ProfileScreen, like Instagram:\npicture, username, bio, stats\nedit profile · #244', 'planned')],
    [('My Space & editors', 'PersonalSpaceScreen\nEditFileCharacter\nEditFileLore', 'solid'),
     ('Document search', 'DocumentSearchScreen\nfrom My Space and a group', 'solid')],
    [('Game management', 'GameManagementScreen\nInviteDialog, JoinGroupDialog\ngroups, create, invite, join', 'solid')],
    [('Group workspace', 'GroupWorkSpaceScreen\nshared files of a group', 'solid')],
    [('Notifications', 'NotificationScreen\nread / unread, bell badge\nopens the related screen · #249', 'planned')],
    [('Game screens', 'GameScreenGM\nGameScreenPlayer\nto be opened from Game\nmanagement (#247)', 'built')],
    [('Soundboard', 'in the GM game screen:\nthe GM taps a sound, every\nplayer\'s phone plays it', 'planned')],
    [('Nearby games', 'MapScreen\nGoogle Maps Compose', 'solid')],
    [('Dice', 'DiceOfflineScreen\n3D die, listens to a\nShakeDetector', 'solid')],
]
viewmodels = [
    [('AuthViewModel', 'uses AuthRepository\none ViewModel, 3 screens\ncalls Credential Manager\nfor Google sign-in', 'solid')],
    [('ProfileViewModel', 'uses ProfileRepository,\nAuthRepository · #243', 'planned')],
    [('PersonalSpaceViewModel', 'uses WorkspaceRepository,\nAuthRepository', 'solid'),
     ('EditFileViewModel', 'uses WorkspaceRepository\nshared by both editors', 'solid'),
     ('DocumentSearchViewModel', 'uses Workspace, Auth repos\n+ GroupRepository for\na group search', 'solid')],
    [('GameManagementViewModel', 'uses GroupRepository,\nAuthRepository\ninvite + join logic (#163)', 'solid')],
    [('GroupWorkspaceViewModel', 'uses GroupRepository,\nWorkspaceRepository,\nAuthRepository', 'solid')],
    [('NotificationViewModel', 'uses NotificationRepository,\nAuthRepository · #248', 'planned')],
    [('GameViewModelGMViewModel', 'uses GameSessionRepository', 'built'),
     ('GamePlayerViewModel', 'uses Workspace, Group,\nAuth repositories', 'built')],
    [('SoundboardViewModel', 'uses SoundboardRepository,\nSoundPlayer', 'planned')],
    [('MapViewModel', 'uses MapRepository,\nMapLocationRepository', 'solid')],
    [('DiceViewModel', 'DiceLogic (local random)\ntakes DiceRepositoryFirestore', 'solid', 'null in the app: rolls\nare not saved yet')],
]
repositories = [
    [('AuthRepository', 'sign in / up, Google,\ncurrent user', 'solid')],
    [('ProfileRepository', 'get / update a profile,\nsave the picture · #242', 'planned')],
    [('WorkspaceRepository', 'folders, characters, lore\nlive updates', 'solid')],
    [('GroupRepository', 'groups, members, roles\ninvite codes, join', 'solid')],
    [],
    [('NotificationRepository', 'create on invites, joins,\ncampaign updates;\nlist, mark as read · #248', 'planned')],
    [('GameSessionRepository', 'sessions, GM data, lore,\nactivities', 'solid')],
    [('SoundboardRepository', 'send and listen to a\nsession\'s sound events', 'planned'),
     ('SoundPlayer', 'plays a bundled sound', 'planned')],
    [('MapRepository', 'map sessions', 'solid'),
     ('MapLocationRepository', 'device location', 'solid')],
    [('DiceRepository interface', 'planned · #170', 'missing'),
     ('ShakeDetector', 'shake events', 'solid')],
]
implementations = [
    [('AuthRepositoryFirebase', 'Firebase Auth SDK', 'solid')],
    [('ProfileRepositoryFirebase', 'users/{uid}: bio, picture\n(small JPEG thumbnail)\nstats counted from\ncampaign_groups, documents', 'planned')],
    [('WorkspaceRepositoryFirestore', 'documents', 'solid')],
    [('GroupRepositoryFirestore', 'campaign_groups, users,\ninvitations (+ redemptions),\ndocuments', 'solid')],
    [],
    [('NotificationRepositoryFirestore', 'users/{uid}/notifications', 'planned')],
    [('GameSessionRepositoryFirestore', 'campaign_groups/{id}/\nactivities, gm_data, gm_lore\nnot created by the app yet', 'built')],
    [('SoundboardRepositoryFirestore', 'campaign_groups/{id}/\nsound_events', 'planned'),
     ('SoundPlayerAndroid', 'SoundPool · sounds in res/raw', 'planned')],
    [('MapRepositoryFirestore', 'map_sessions', 'solid'),
     ('MapLocationRepositoryAndroid', 'LocationManager + Geocoder', 'solid')],
    [('DiceRepositoryFirestore', 'campaign_groups/{id}/dice_rolls\nneeds AuthRepository\nnot created by the app yet', 'built',
      'imports ui.dice types\n(data layer → UI)'),
     ('AccelerometerShakeDetector', 'SensorManager listener', 'solid')],
]
PLANNED_COLUMNS = (PR, NO, SB)

# --- Layout -----------------------------------------------------------------------------------
W, GAP, X0 = 270, 16, 210
xs = [X0 + i * (W + GAP) for i in range(len(COLUMNS))]
BAND_X, BAND_W = 192, xs[-1] + W + 50 - 192
PAD, BAND_GAP, STACK_GAP = 16, 64, 10

txt(200, 12, 'JDRNexus — App architecture · M2', 36, width=1400)
txt(200, 64, 'Arrows mean “depends on” · Each ViewModel lists every repository it uses · '
             'Dashed boxes are planned', 18, width=2100)


def legend(x, y):
    items = [('implemented', 'solid', '#ffffff'), ('built, not used by the app yet', 'built', '#f1f3f5'),
             ('planned', 'planned', '#ffffff'), ('planned interface (not written yet)', 'missing', '#fff5f5')]
    for label, style, color in items:
        kwargs = dict(backgroundColor=color, roundness={'type': 3})
        kwargs.update(STYLES[style])
        base('rectangle', x, y, 34, 22, **kwargs)
        txt(x + 42, y, label, 16, width=len(label) * 9 + 20)
        x += 70 + len(label) * 10
    a = base('arrow', x, y + 11, 40, 0, points=[[0, 0], [40, 0]], startArrowhead=None, endArrowhead='arrow',
             roundness={'type': 2}, elbowed=False, strokeColor=RED, strokeWidth=2, startBinding=None,
             endBinding=None)
    txt(x + 50, y, 'uses the Firebase/Android class directly instead of its interface', 16, color=RED, width=700)
    return a


legend(200, 100)

y = 150
rows = []
bands = [('Screens', 'UI layer', screens, GREEN), ('ViewModels', 'UI state', viewmodels, LIGHT_GREEN),
         ('Repository', 'interfaces', repositories, BLUE), ('Implementations', 'Firebase / Android', implementations, LAVENDER)]
band_colors = ['#f3faf5', '#f6fbf7', '#f3f7fd', '#f7f5fd']
for (label, sub, cells, color), band_color in zip(bands, band_colors):
    heights = [sum(card_height(c[0], c[1], W, c[3] if len(c) > 3 else None) for c in cell)
               + STACK_GAP * max(len(cell) - 1, 0) for cell in cells]
    band_h = max(heights) + 2 * PAD
    base('rectangle', BAND_X, y, BAND_W, band_h, backgroundColor=band_color, strokeColor='#cad1da', roughness=.5,
         roundness={'type': 3})
    txt(16, y + 18, label, 24, width=170)
    txt(16, y + 52, sub, 17, width=170)
    row = []
    for x, cell in zip(xs, cells):
        cy, stack = y + PAD, []
        for c in cell:
            box = card(x, cy, W, c[0], c[1], color, c[2], note=c[3] if len(c) > 3 else None)
            stack.append(box)
            cy += box['height'] + STACK_GAP
        row.append(stack)
    rows.append(row)
    y += band_h + BAND_GAP

# Data sources & device services
src_y = y
base('rectangle', BAND_X, src_y, BAND_W, 140, backgroundColor='#fffaf0', strokeColor='#cad1da', roughness=.5,
     roundness={'type': 3})
txt(16, src_y + 18, 'Data sources', 24, width=175)
txt(16, src_y + 52, '& device services', 17, width=180)
auth_src = card(xs[A], src_y + PAD, W, 'Firebase Auth', 'Email/password + Google', YELLOW)
fs_w = xs[GS] + W - xs[PR]
firestore = card(xs[PR], src_y + PAD, fs_w, 'Cloud Firestore · access guarded by firestore.rules',
                 'users · documents · invitations/{id}/redemptions · map_sessions\n'
                 'campaign_groups/{id}/ dice_rolls, activities, gm_data, gm_lore\n'
                 'planned: users/{uid} bio + picture thumbnail · users/{uid}/notifications · campaign_groups/{id}/sound_events', YELLOW)
speaker = card(xs[SB], src_y + PAD, W, 'Phone speaker', 'audio output', YELLOW, 'planned-src')
gps = card(xs[MP], src_y + PAD, W, 'GPS + Google Maps', 'location services, Maps SDK', YELLOW)
accel = card(xs[DI], src_y + PAD, W, 'Accelerometer', 'device motion sensor', YELLOW)

S, V, R, I = rows


def first(cell):
    return cell[0]


def last(cell):
    return cell[-1]


# Screens -> ViewModels, ViewModels -> repositories, repositories -> implementations (same column).
for c in range(len(COLUMNS)):
    arrow(last(S[c]), first(V[c]), dashed=c in PLANNED_COLUMNS)
for c in (A, PR, PS, CG, NO, GS, SB, MP):
    arrow(last(V[c]), first(R[c]), dashed=c in PLANNED_COLUMNS)
for c in (A, PR, PS, CG, NO, GS, SB, MP):
    arrow(last(R[c]), first(I[c]), dashed=c in PLANNED_COLUMNS)

# Group workspace has no repository of its own: it uses the group and workspace repositories.
gw = last(V[GW])
lane = R[PS][0]['y'] - 30
arrow(gw, first(R[CG]), via=[[gw['x'] + W * .35, lane], [xs[CG] + W * .8, lane]], af=.35, bf=.8)
arrow(gw, first(R[PS]), via=[[gw['x'] + W * .15, lane - 14], [xs[PS] + W * .8, lane - 14]], af=.15, bf=.8)

# Implementations -> data sources.
mid = lambda box: box['y'] + box['height'] / 2
fs_right = xs[GS] + W
arrow(last(I[A]), auth_src)
for c in (PR, PS, CG, NO, GS):
    arrow(last(I[c]), firestore, bf=(xs[c] + W / 2 - xs[PR]) / fs_w, dashed=c in PLANNED_COLUMNS)
sb_impl, player_impl = I[SB]
map_impl, loc_impl = I[MP]
dice_impl, accel_impl = I[DI]
arrow(player_impl, speaker, dashed=True)
arrow(loc_impl, gps)
arrow(accel_impl, accel)
# These start on the upper card of their column (dot = start) and pass beside the card below it.
for box, col, k in ((sb_impl, SB, 1), (map_impl, MP, 2), (dice_impl, DI, 3)):
    arrow(box, firestore, start=[xs[col] - 6, mid(box)], dot=True, dashed=col in PLANNED_COLUMNS,
          via=[[xs[col] - 8, mid(box)], [xs[col] - 8, firestore['y'] - 8 - 14 * k],
               [fs_right - 20 * k, firestore['y'] - 8 - 14 * k]],
          end=[fs_right - 20 * k, firestore['y'] - 6], bind=False)

# Dice: the shake detector sits below the dice repository, so its arrow uses the free lane on the right.
right = xs[DI] + W
shake = R[DI][1]
arrow(shake, accel_impl, start=[right + 6, mid(shake)], dot=True,
      via=[[right + 14, mid(shake)], [right + 14, accel_impl['y'] + accel_impl['height'] * .75]],
      end=[right + 6, accel_impl['y'] + accel_impl['height'] * .75], bind=False)

# Layer violations, in red.
gs_impl = first(I[GS])
lane_gs = gs_impl['y'] - 34
arrow(gs_impl, dice_impl, color=RED, start=[gs_impl['x'] + W * .82, gs_impl['y'] - 6], dot=True,
      via=[[gs_impl['x'] + W * .82, lane_gs], [xs[DI] + W * .62, lane_gs]],
      end=[xs[DI] + W * .62, dice_impl['y'] - 6], bind=False)
txt(xs[GS] + W * .82 + 12, lane_gs - 44, 'saves shared rolls\n· no interface', 15, color=RED, width=150)
dice_vm = first(V[DI])
arrow(dice_vm, dice_impl, color=RED, start=[xs[DI] + 14, dice_vm['y'] + dice_vm['height'] + 6],
      via=[[xs[DI] - 4, dice_vm['y'] + dice_vm['height'] + 22], [xs[DI] - 4, dice_impl['y'] - 16],
           [xs[DI] + 30, dice_impl['y'] - 16]],
      end=[xs[DI] + 30, dice_impl['y'] - 6], bind=False)
txt(xs[DI] + 22, dice_vm['y'] + dice_vm['height'] + 10, 'no interface yet', 15, color=RED, width=150)
dice_screen = first(S[DI])
arrow(dice_screen, accel_impl, color=RED, start=[right + 6, mid(dice_screen)],
      via=[[right + 32, mid(dice_screen)], [right + 32, accel_impl['y'] + 12]],
      end=[right + 6, accel_impl['y'] + 12], bind=False)
txt(xs[DI] + 172, dice_screen['y'] + dice_screen['height'] + 8, 'screen\nbuilds it →', 15, color=RED, width=100)
auth_vm, auth_impl = first(V[A]), first(I[A])
arrow(auth_vm, auth_impl, color=RED, start=[auth_vm['x'] + 12, auth_vm['y'] + auth_vm['height'] + 6],
      via=[[xs[A] - 6, auth_vm['y'] + auth_vm['height'] + 22], [xs[A] - 6, auth_impl['y'] - 16],
           [xs[A] + 24, auth_impl['y'] - 16]],
      end=[xs[A] + 24, auth_impl['y'] - 6], bind=False)
txt(xs[A] + 16, auth_vm['y'] + auth_vm['height'] + 8, 'factory\ncreates it', 15, color=RED, width=90)
# PersonalSpaceViewModel -> AuthRepositoryFirebase runs down the gap left of its column, then left above the
# implementations band, past the Profile column.
ps_vm = first(V[PS])
lane_ps = auth_impl['y'] - 30
arrow(ps_vm, auth_impl, color=RED, start=[xs[PS] - 4, mid(ps_vm)], dot=True,
      via=[[xs[PS] - 10, mid(ps_vm)], [xs[PS] - 10, lane_ps], [xs[A] + W * .8, lane_ps]],
      end=[xs[A] + W * .8, auth_impl['y'] - 6], bind=False)
txt(xs[PR] + 10, lane_ps - 44, 'default\ncreates it', 15, color=RED, width=90)

notes_y = src_y + 140 + 24
notes = [
    ('Red = places where the code skips a layer today:', RED),
    ('  •  DiceViewModel takes DiceRepositoryFirestore: there is no DiceRepository interface yet (planned in #170)', RED),
    ('  •  GameSessionRepositoryFirestore saves shared rolls through DiceRepositoryFirestore, for the same reason', RED),
    ('  •  DiceOfflineScreen creates AccelerometerShakeDetector itself instead of receiving a ShakeDetector', RED),
    ('  •  AuthViewModel.Factory creates AuthRepositoryFirebase itself', RED),
    ('  •  PersonalSpaceViewModel creates AuthRepositoryFirebase by default (MainActivity builds it with viewModel())', RED),
    ('  •  DiceLogic and DiceRepositoryFirestore (data layer) import dice screen types from ui.dice, such as DiceRollResult', RED),
]
for i, (line, color) in enumerate(notes):
    txt(205, notes_y + i * 28 + (8 if color == INK else 0), line, 18, color=color, width=2100)

doc = {'type': 'excalidraw', 'version': 2, 'source': 'https://excalidraw.com', 'elements': elements,
       'appState': {'viewBackgroundColor': '#ffffff', 'gridSize': None}, 'files': {}}
p = Path(__file__).with_name('jdrnexus-architecture-m2.excalidraw')
p.write_text(json.dumps(doc, indent=2))
ids = {e['id'] for e in elements}
assert len(ids) == len(elements)
for e in elements:
    for k in ('startBinding', 'endBinding'):
        if e.get(k):
            assert e[k]['elementId'] in ids
print(f'{p}: {len(elements)} elements, {sum(e["type"] == "arrow" for e in elements)} arrows, valid bindings')
