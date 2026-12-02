import sys
from spec_lib2 import Spec
import reel_svg as RS
S = Spec(sys.argv[1], 'v54', mood='serious'); T, TE = S.T, S.TE
D = S.tl['dur']; G = '#37F59B'; R = '#FF4D5E'; Y = '#FFC53D'; K = S.kin; Bh = S.behind; B = S.broll
def anim(t0, t1, html, y=150, x=90, w=900):
    S.fx('whoosh_soft', t0 - 0.05, -17)
    return S.add({'type': 'anim', 't0': t0, 't1': t1, 'x': x, 'y': y, 'w': w, 'html': html}, sfx=False)

# ---------------- hook: sleep is not "eyes shut, eyes open"
B(50931, 0.3, T('agar') - 0.05, off=0.5)
K(0.05, T('agar') - 0.05, ['SLEEP = EYES SHUT,', 'EYES OPEN?'], x=540, y=300, sizes=[90, 120], anim='slam', stagger=1.4)
K(T('agar') - 0.03, T('aapke') - 0.05, ['~COMPLETELY WRONG~'], x=540, y=330, sizes=[120], anim='slam')
h0 = T('aapke') - 0.08; h1 = T('stage') - 0.08
S.card(h0, h1)
anim(h0, h1, RS.hypnogram(h0 + 0.1, head='ALL NIGHT: A 4-STAGE SYSTEM', t_n3=T('teesra') - 0.1), y=170)
K(T('teesra') - 0.05, h1, ['STAGE 3 MATTERS MOST'], x=540, y=860, sizes=[52], font='oswald', anim='rise', fit=1000)
# ---------------- stage 1
a0 = T('stage') - 0.08; a1 = T('toh', T('neend', T('5%'))) - 0.08
S.card(a0, a1)
S.add({'type': 'chain', 't0': a0, 't1': a1, 'y': 150, 'title': 'Stage 1: N1 (light sleep)', 'show': 4, 'items': [
    {'t': T('halki'), 'text': '*Light* sleep'}, {'t': T('saat'), 'text': 'Falls in within *1-7 minutes*'},
    {'t': T('slow'), 'text': 'Body slows, *muscles relax*', 'st': 'down', 'stc': 'green'}, {'t': T('jagaaye'), 'text': 'Woken up? "I *wasn\'t asleep*"'},
    {'t': T('5%'), 'text': 'Just *5%* of your sleep'}]})
Bh(T('toh', T('neend', T('5%'))) - 0.05, T('stage', T('means')) - 0.05, 'STAGE 1 = 5%', size=200, color=Y)
# ---------------- stage 2
b0 = T('stage', T('means')) - 0.08; b1 = T('stage', T('calculate')) - 0.08
S.card(b0, b1)
S.add({'type': 'chain', 't0': b0, 't1': b1, 'y': 150, 'title': 'Stage 2: N2', 'show': 4, 'items': [
    {'t': T('beginning'), 'text': 'Real sleep *begins*'}, {'t': T('temperature'), 'text': 'Body temperature *drops*', 'st': 'down', 'stc': 'green'},
    {'t': T('heart'), 'text': 'Heart rate *slows*', 'st': 'down', 'stc': 'green'}, {'t': T('50%'), 'text': 'About *50%* of your night'},
    {'t': T('sort'), 'text': 'Brain *sorts information*'}, {'t': T('rakhna'), 'text': 'What to *keep*, what to *delete*'}]})
# ---------------- stage 3: deep sleep
K(T('stage', T('calculate')) - 0.03, T('ye', T('n3')) - 0.05, ['STAGE 3: N3', '*DEEP SLEEP*'], x=540, y=300, sizes=[96, 150], anim='slam', stagger=1.4)
K(T('ye', T('n3')) - 0.03, T('isme') - 0.05, ['THE MOST', '*IMPORTANT* STAGE'], x=540, y=300, sizes=[96, 110], anim='rise', stagger=0.8)
c0 = T('isme') - 0.08; c1 = T('toh', T('pehle')) - 0.08
S.card(c0, c1)
S.add({'type': 'chain', 't0': c0, 't1': c1, 'y': 150, 'title': 'Stage 3: deep sleep', 'show': 4, 'items': [
    {'t': T('hormone'), 'text': '*Growth hormone* released', 'st': 'up', 'stc': 'green'}, {'t': T('repair'), 'text': '*Muscle repair*'},
    {'t': T('repair', T('isi')), 'text': 'Gym damage *rebuilt*'}, {'t': T('bones'), 'text': 'Bones get *stronger*', 'st': 'up', 'stc': 'green'},
    {'t': T('immune'), 'text': 'Immune system *rebuilds*', 'st': 'up', 'stc': 'green'}, {'t': T('pehle'), 'text': 'Mostly in the *first half* of the night'}]})
K(T('toh', T('pehle')) - 0.03, T('agar', T('kitna')) - 0.05, ['NOW YOU KNOW WHY', 'DEEP SLEEP *MATTERS*'], x=540, y=300, sizes=[84, 100], anim='rise', stagger=1.4)
B(44411, T('agar', T('kitna')) - 0.05, T('stage', T('sakti')) - 0.05, off=0.8)
K(T('agar', T('kitna')) - 0.03, T('stage', T('sakti')) - 0.05, ['MISS STAGE 3?', '~NO RECOVERY. NO GAINS.~'], x=540, y=300, sizes=[120, 76], anim='slam', stagger=1.6)
# ---------------- stage 4: REM
K(T('stage', T('sakti')) - 0.03, T('yahan') - 0.05, ['STAGE 4: *REM*', 'RAPID EYE MOVEMENT'], x=540, y=300, sizes=[130, 64], anim='slam', stagger=1.0)
Bh(T('yahan') - 0.05, T('aur', T('sapne')) - 0.05, 'DREAMS', size=280, color=R)
K(T('aur', T('sapne')) - 0.03, T('rem', T('active')) - 0.05, ['YOUR BRAIN:', 'ALMOST *AWAKE*'], x=540, y=300, sizes=[96, 130], anim='rise', stagger=1.2)
r0 = T('rem', T('active')) - 0.08; r1 = T('ab', T('doosre')) - 0.08
S.card(r0, r1)
S.add({'type': 'chain', 't0': r0, 't1': r1, 'y': 150, 'title': 'Stage 4: REM sleep', 'show': 4, 'items': [
    {'t': T('consolidation'), 'text': '*Memory* consolidation'}, {'t': T('permanent'), 'text': 'Memories become *permanent*'},
    {'t': T('emotions'), 'text': 'Emotions *processed*'}, {'t': T('creativity'), 'text': '*Creativity* builds', 'st': 'up', 'stc': 'green'},
    {'t': T('20'), 'text': '*20-25%* of your sleep'}, {'t': T('doosre'), 'text': 'Mostly in the *second half*'}]})
# ---------------- what you lose
l0 = T('ab', T('doosre')) - 0.08; l1 = T('agli') - 0.08
S.card(l0, l1)
anim(l0, l1, RS.hypnogram(l0 + 0.1, head='WHAT YOU LOSE', t_n3=l0 + 0.6, t_rem=l0 + 0.9, t_halves=l0 + 1.2, t_late=T('deri') - 0.1, t_early=T('jaldi') - 0.1), y=170)
K(T('poori') - 0.05, l1, ['YOU NEED THE *WHOLE NIGHT*'], x=540, y=900, sizes=[56], font='oswald', anim='rise', fit=1000)
# ---------------- next video + share
K(T('agli') - 0.03, T('kaun') - 0.05, ['NEXT VIDEO:', 'WHAT BAD SLEEP *DOES TO YOU*'], x=540, y=300, sizes=[96, 76], anim='slam', stagger=0.9)
K(T('kaun') - 0.03, T('toh', T('toot')) - 0.05, ['THE NEURAL PATHWAY', 'THAT ~BREAKS~'], x=540, y=300, sizes=[84, 120], anim='rise', stagger=1.4)
K(T('toh', T('toot')) - 0.03, T('un', T('kyunki')) - 0.05, ['SAVE IT.', '*SHARE IT WITH YOUR PARENTS*'], x=540, y=300, sizes=[120, 72], anim='slam', stagger=1.0)
B(4911, T('un', T('kyunki')) - 0.05, T('mera') - 0.05, off=0.5)
K(T('un', T('kyunki')) - 0.03, T('mera') - 0.05, ['SHORT ON SLEEP.', '*ADDICTED TO PHONES.*'], x=540, y=300, sizes=[90, 90], anim='slam', stagger=2.2)
cta = T('mera') - 0.05
S.add({'type': 'cta', 't0': cta, 't1': D + 2, 'y': 980, 'kicker': 'Sleep series: episode 2', 'title': 'The 4 stages<br>*of sleep*', 'sub': 'My job was to bring you the science. The decision is yours.', 'button': 'FOLLOW', 'hideCaps': True})
S.punch(cta, 0.06, 99)
S.alt_zoom([1.0, 1.22, 1.08, 1.32]); S.cam['faceY'] = 0.40; S.cam['grain'] = 4
S.cam['card'] = {'rect': [80, 1010, 920, 800], 'r': 44, 'scale': 1.1, 'faceY': 0.5}
caps = S.captions(hl_pats=[r'sona', r'sone', r'galat', r'system', r'stages?', r'teesra', r'important', r'n1', r'n2', r'n3', r'halki', r'neend', r'saat', r'minute',
                           r'slow', r'relax', r'5%', r'50%', r'real', r'beginning', r'temperature', r'heart', r'brain', r'sort', r'delete', r'deep', r'sleep',
                           r'growth', r'hormone', r'repair', r'muscles?', r'bones', r'immune', r'pehle', r'half', r'recovery', r'rem', r'rapid', r'sapne',
                           r'active', r'memory', r'consolidation', r'permanent', r'emotions', r'creativity', r'20', r'25', r'doosre', r'deri', r'jaldi',
                           r'miss', r'poori', r'neural', r'toot', r'save', r'parents', r'share', r'phone', r'addict', r'science'])
S.save(caps, cta_t=cta, hold=1.0, brand={'text': 'Fit<b>Finfluencer</b>', 't0': 3.0, 't1': cta})
