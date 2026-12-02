import sys
from spec_lib2 import Spec
import reel_svg as RS
S = Spec(sys.argv[1], 'v59', mood='serious'); T, TE = S.T, S.TE
D = S.tl['dur']; G = '#37F59B'; R = '#FF4D5E'; Y = '#FFC53D'; K = S.kin; Bh = S.behind; B = S.broll
def anim(t0, t1, html, y=150, x=90, w=900):
    S.fx('whoosh_soft', t0 - 0.05, -17)
    return S.add({'type': 'anim', 't0': t0, 't1': t1, 'x': x, 'y': y, 'w': w, 'html': html}, sfx=False)
def card(t0, t1): S.card(t0 - 0.05, t1 - 0.05)
def myth(t0, t1, n, claim, s2=76):
    K(t0, t1, [f'MYTH #{n}', f'"{claim}"'], x=540, y=300, sizes=[110, s2], anim='slam', stagger=0.5)
# ---------------- hook: everyone will sell you a cure
B(2856, 0.1, 4.25, off=1.0)
K(0.05, 4.25, ['THOUSANDS WILL', 'SELL YOU A *CURE*'], x=540, y=300, sizes=[96, 110], anim='slam', stagger=1.6)
card(4.3, 18.6)
S.add({'type': 'checklist', 't0': 4.25, 't1': 18.55, 'y': 170, 'title': 'What they will sell you', 'items': [
    {'t': 4.7, 'text': 'A cream: *"cured in 7 days"*', 'mark': 'x'}, {'t': 7.5, 'text': 'A powder: *"cured for life"*', 'mark': 'x'},
    {'t': 15.4, 'text': 'A baba\'s hand: *"cured"*', 'mark': 'x'}]})
K(18.6, 24.15, ['THE TRUTH:', 'WHAT WORKS, WHAT *DOESN\'T*'], x=540, y=300, sizes=[110, 80], anim='rise', stagger=2.4)
# ---------------- myth 1: permanent cure
myth(24.2, 29.25, 1, 'PSORIASIS CAN BE *PERMANENTLY CURED*', s2=66)
K(29.3, 30.65, ['~NO~'], x=540, y=330, sizes=[220], anim='slam')
B(4773, 30.7, 36.85, off=1.0)
K(30.7, 36.85, ['NO SCIENCE HAS A', '*PERMANENT CURE* YET'], x=540, y=300, sizes=[84, 100], anim='rise', stagger=2.0)
card(36.9, 50.3)
S.add({'type': 'checklist', 't0': 36.85, 't1': 50.25, 'y': 170, 'title': 'The truth about psoriasis', 'items': [
    {'t': 38.2, 'text': '*Autoimmune*, written in your genes', 'mark': 'check'}, {'t': 42.2, 'text': 'It can be *managed*', 'mark': 'check'},
    {'t': 43.7, 'text': '*Remission*: patches can vanish', 'mark': 'check'}, {'t': 48.4, 'text': 'A *permanent cure*', 'mark': 'x'}]})
K(50.3, 55.35, ['PROMISING A CURE?', 'THEY WANT YOUR *MONEY*'], x=540, y=300, sizes=[96, 104], anim='slam', stagger=2.7)
K(54.1, 55.35, ['NOT YOUR HEALTH'], x=540, y=1180, sizes=[60], font='oswald', anim='rise', fit=1000)
# ---------------- myth 2: just a cream
myth(55.4, 60.35, 2, 'JUST APPLY A *CREAM*')
K(60.4, 64.95, ['IT\'S NOT A', '*SKIN-SURFACE* DISEASE'], x=540, y=300, sizes=[100, 96], anim='rise', stagger=1.0)
K(65.0, 70.85, ['IT STARTS INSIDE:', 'YOUR *IMMUNE SYSTEM*'], x=540, y=300, sizes=[90, 110], anim='slam', stagger=1.3)
card(70.9, 79.65)
S.add({'type': 'checklist', 't0': 70.85, 't1': 79.6, 'y': 170, 'title': 'What a cream can do', 'items': [
    {'t': 73.3, 'text': 'Calm the *redness*', 'mark': 'check'}, {'t': 74.1, 'text': 'Ease the *dryness*', 'mark': 'check'},
    {'t': 75.5, 'text': 'Reach the *root cause*', 'mark': 'x'}]})
K(79.7, 83.55, ['HOUSE ON FIRE.', 'YOU\'RE *PAINTING THE WALLS*'], x=540, y=300, sizes=[110, 80], anim='slam', stagger=2.4)
# ---------------- myth 3: diet alone, no doctor
myth(83.6, 88.25, 3, 'DIET ALONE. *NO DOCTOR.*')
K(88.3, 89.55, ['~WRONG~'], x=540, y=330, sizes=[200], anim='slam')
K(89.6, 92.95, ['DIET MATTERS.', '*A LOT.*'], x=540, y=300, sizes=[110, 130], anim='rise', stagger=1.4)
K(93.0, 98.65, ['52%'], x=540, y=230, sizes=[300], font='anton', anim='slam', color=G)
K(93.6, 98.65, ['IMPROVED', 'WITH *DIET*'], x=540, y=560, sizes=[70, 90], anim='rise', stagger=1.6)
K(98.7, 103.05, ['MODERATE TO SEVERE?', '*DIET ISN\'T ENOUGH*'], x=540, y=300, sizes=[90, 96], anim='slam', stagger=2.6)
c0 = 103.1; c1 = 116.35
card(c0, c1)
anim(c0 - 0.05, c1 - 0.05, RS.study_card(c0 + 0.05, '2025 DATA', 'IL-17 / IL-23', ['Inhibitors: among the most', 'effective treatments today'], 108.3), y=170)
K(108.3, c1 - 0.05, ['THEY TARGET THE EXACT IMMUNE PATHWAY'], x=540, y=800, sizes=[46], font='oswald', anim='rise', fit=1000)
K(116.4, 121.75, ['THEY *BLOCK* IT.', 'THEY DON\'T ~CURE~ IT.'], x=540, y=300, sizes=[110, 96], anim='slam', stagger=2.6)
# ---------------- myth 4: contagious
myth(121.8, 128.35, 4, 'IT SPREADS BY *TOUCH*')
K(128.4, 129.85, ['THE MOST', '*DANGEROUS* MYTH'], x=540, y=300, sizes=[96, 120], anim='slam', stagger=0.4)
K(129.9, 137.25, ['DYING OF', '*SHAME*, EVERY DAY'], x=540, y=300, sizes=[100, 110], anim='rise', stagger=2.6)
K(137.3, 140.65, ['THIS MYTH', '*ISOLATES* PEOPLE'], x=540, y=300, sizes=[96, 120], anim='slam', stagger=0.8)
K(140.7, 144.45, ['TOO ASHAMED', 'TO *MEET PEOPLE*'], x=540, y=300, sizes=[100, 110], anim='rise', stagger=1.4)
K(144.5, 150.15, ['AUTOIMMUNE: YOUR BODY', 'ATTACKS *YOUR OWN SKIN*'], x=540, y=300, sizes=[76, 90], anim='slam', stagger=2.0)
card(150.2, 155.85)
S.add({'type': 'checklist', 't0': 150.15, 't1': 155.8, 'y': 170, 'title': 'Psoriasis does NOT spread by', 'items': [
    {'t': 150.2, 'text': '*Touch*', 'mark': 'x'}, {'t': 151.9, 'text': 'Sharing *food*', 'mark': 'x'}, {'t': 153.7, 'text': 'Sitting *close*', 'mark': 'x'}]})
K(152.5, 155.8, ['IT IS ^NOT CONTAGIOUS^'], x=540, y=860, sizes=[60], font='oswald', anim='rise', fit=1000)
# ---------------- my mother
K(155.9, 160.15, ['MOM TRIED', '*"CURES"* FOR YEARS'], x=540, y=300, sizes=[100, 110], anim='slam', stagger=1.0)
K(160.2, 163.85, ['A DOCTOR EVEN INJECTED', 'HER *PSORIASIS PATCH*'], x=540, y=300, sizes=[76, 90], anim='rise', stagger=1.6)
K(163.9, 168.65, ['WE TRUSTED IT.', 'IT ~DIDN\'T WORK~'], x=540, y=300, sizes=[100, 100], anim='slam', stagger=3.8)
K(168.7, 175.05, ['WE DIDN\'T KNOW', 'WHAT TO DO, WHAT *NOT TO DO*'], x=540, y=300, sizes=[96, 76], anim='rise', stagger=2.6)
K(175.1, 177.55, ['A LITTLE READING =', '*AWARENESS*'], x=540, y=300, sizes=[90, 130], anim='slam', stagger=0.8)
S.add({'type': 'chips', 't0': 177.6, 't1': 185.95, 'y': 220, 'items': [
    {'t': 181.2, 'text': '*Triggers*'}, {'t': 182.3, 'text': '*Pathways*'}, {'t': 184.8, 'text': 'Then: *control*'}]})
K(186.0, 189.65, ['STEP BY STEP:', 'MOM IS *BETTER* TODAY'], x=540, y=300, sizes=[90, 96], anim='slam', stagger=2.0)
K(189.7, 193.35, ['NOT PERFECT.', 'NOT *FULLY CLEAR*'], x=540, y=300, sizes=[100, 100], anim='rise', stagger=0.9)
K(193.4, 198.65, ['80%+'], x=540, y=230, sizes=[300], font='anton', anim='slam', color=G)
K(194.0, 198.65, ['IMPROVEMENT', 'AFTER *6 YEARS*'], x=540, y=560, sizes=[70, 90], anim='rise', stagger=4.7)
K(200.6, 207.55, ['DON\'T FALL FOR', '*FAKE CURES*'], x=540, y=300, sizes=[100, 130], anim='slam', stagger=1.6)
K(204.9, 207.55, ['UNDERSTAND IT. DO WHAT WORKS.'], x=540, y=1180, sizes=[56], font='oswald', anim='rise', fit=1000)
cta = 207.6
S.add({'type': 'cta', 't0': cta, 't1': D + 2, 'y': 980, 'kicker': 'Psoriasis: 4 myths', 'title': 'No fake cures.<br>*Just science.*', 'sub': 'My job was to bring you the science. The decision is yours.', 'button': 'FOLLOW', 'hideCaps': True})
S.punch(cta, 0.06, 99)
S.alt_zoom([1.0, 1.22, 1.08, 1.32]); S.cam['faceY'] = 0.40; S.cam['grain'] = 4
S.cam['card'] = {'rect': [80, 1010, 920, 800], 'r': 44, 'scale': 1.1, 'faceY': 0.5}
caps = S.captions(hl_pats=[r'psoriasis', r'hazaaron', r'cure', r'bech', r'cream', r'saat', r'powder', r'lifetime', r'baba', r'haath', r'sach', r'myth',
                           r'permanently', r'permanent', r'science', r'autoimmune', r'genes', r'manage', r'remission', r'gaayab', r'promise', r'paisa', r'health',
                           r'bahar', r'immune', r'khilwaad', r'symptoms', r'redness', r'dryness', r'root', r'cause', r'aag', r'paint', r'diet', r'doctor',
                           r'galat', r'52%', r'sudhaar', r'moderate', r'severe', r'il.?17', r'il.?23', r'inhibitors', r'pathway', r'2025', r'effective', r'block',
                           r'chhoone', r'phailta', r'khatarnaak', r'sharam', r'isolate', r'chamdi', r'attack', r'khaane', r'baithne', r'mummy', r'injection',
                           r'bewakoof', r'padhaai', r'aware', r'triggers', r'control', r'better', r'80%', r'jhoothe', r'saal'])
S.save(caps, cta_t=cta, hold=1.0, brand={'text': 'Fit<b>Finfluencer</b>', 't0': 3.0, 't1': cta})
