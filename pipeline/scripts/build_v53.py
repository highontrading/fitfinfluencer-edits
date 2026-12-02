import sys
from spec_lib2 import Spec
import reel_svg as RS
S = Spec(sys.argv[1], 'v53', mood='serious'); T, TE = S.T, S.TE
D = S.tl['dur']; G = '#37F59B'; R = '#FF4D5E'; Y = '#FFC53D'; K = S.kin; Bh = S.behind; B = S.broll
def anim(t0, t1, html, y=150, x=90, w=900):
    S.fx('whoosh_soft', t0 - 0.05, -17)
    return S.add({'type': 'anim', 't0': t0, 't1': t1, 'x': x, 'y': y, 'w': w, 'html': html}, sfx=False)

# ---------------- hook: a third of your life
B(42896, T('ek') - 0.05, T('aur') - 0.05, off=0.8)
K(0.05, T('aur') - 0.05, ['1/3 OF YOUR LIFE:', '*ASLEEP*'], x=540, y=300, sizes=[90, 150], anim='slam', stagger=0.9)
K(T('aur') - 0.03, T('lekin') - 0.05, ['FEELS LIKE', '~WASTED TIME~'], x=540, y=300, sizes=[90, 120], anim='rise', stagger=0.7)
K(T('lekin') - 0.03, T('saath', T('kharab')) - 0.05, ['WHAT ONE BAD NIGHT', 'DOES TO *YOUR BRAIN*'], x=540, y=300, sizes=[80, 96], anim='rise', stagger=0.9)
Bh(T('phat') - 0.6, T('sirf', T('phat')) - 0.05, 'MIND-BLOWING', size=210, color=Y)
# ---------------- one night = 1-2 years older (J Neurosci, 134 people)
a0 = T('sirf', T('phat')) - 0.08; a1 = T('aur', T('boodhe')) - 0.08
S.card(a0, a1)
anim(a0, a1, RS.brain_age(a0 + 0.1, T('saal') - 0.4, 0, 2, label='ONE SLEEPLESS NIGHT', sub='Brain age: up to 1-2 years older', unit=' YRS OLDER'))
s0 = T('aur', T('boodhe')) - 0.08; s1 = T('ab', T('physically')) - 0.08
S.card(s0, s1)
anim(s0, s1, RS.study_card(s0 + 0.1, 'JOURNAL OF NEUROSCIENCE', '134 PEOPLE', ['Kept awake for one night:', 'brain scans looked older'], T('scans')), y=170)
Bh(T('physically') - 0.05, T('ab', T('physically')) - 0.05, 'AGEING', size=260, color=R)
# ---------------- 5-6 hours for "productivity"
B(28886, T('ab', T('physically')) - 0.05, T('productive') - 0.05, off=0.6)
K(T('ab', T('physically')) - 0.03, T('productive') - 0.05, ['5-6 HOURS', 'EVERY NIGHT'], x=540, y=300, sizes=[140, 90], anim='slam', stagger=0.8)
K(T('productive') - 0.03, T('ageing') - 0.05, ['"TO BE *PRODUCTIVE*"'], x=540, y=330, sizes=[86], anim='rise')
K(T('ageing') - 0.03, T('aur', T('ageing')) - 0.05, ['YOU\'RE *AGEING*', 'YOUR BRAIN ~FASTER~'], x=540, y=300, sizes=[100, 90], anim='slam', stagger=0.8)
# ---------------- 27,000+ people: brain age gap
K(T('aur', T('ageing')) - 0.03, T('ek', T('ageing')) - 0.05, ['NOT JUST', 'YOUR BRAIN'], x=540, y=300, sizes=[100, 110], anim='rise', stagger=0.6)
K(T('ek', T('ageing')) - 0.03, T('jitni') - 0.05, ['ANOTHER STUDY:', '*27,000+* PEOPLE'], x=540, y=300, sizes=[90, 130], anim='slam', stagger=0.9)
K(T('jitni') - 0.03, T('matlab') - 0.05, ['WORSE SLEEP =', 'BIGGER *BRAIN AGE GAP*'], x=540, y=300, sizes=[96, 90], anim='rise', stagger=1.1)
g0 = T('matlab') - 0.08; g1 = T('ek', T('38')) - 0.08
S.card(g0, g1)
anim(g0, g1, RS.brain_age(g0 + 0.1, T('38') - 0.9, 30, 38, label='YOUR AGE: 30. YOUR BRAIN:', sub='Example: poor sleep widens the gap', unit=''))
# ---------------- OHSU: poor sleep second only to smoking
o0 = T('ek', T('38')) - 0.08; o1 = T('aap', T('death')) - 0.08
S.card(o0, o1)
anim(o0, o1, RS.ranking(o0 + 0.1, [('Smoking', 1.0, T('smoking') - 0.1, R), ('Poor sleep', 0.84, T('kharab', T('smoking')) - 0.1, Y)],
                        head='OHSU: LINKED TO A SHORTER LIFE'), y=200)
K(T('reason', T('smoking')) - 0.05, o1, ['#2 FACTOR IN EARLY DEATH'], x=540, y=780, sizes=[52], font='oswald', anim='rise', fit=1000)
# ---------------- what sleep does
B(44411, T('aap', T('death')) - 0.05, T('aap', T('recovery')) - 0.05, off=1.0)
K(T('aap', T('death')) - 0.03, T('aap', T('recovery')) - 0.05, ['GYM?', '*RECOVERY* HAPPENS IN SLEEP'], x=540, y=300, sizes=[120, 72], anim='slam', stagger=0.6)
B(4761, T('aap', T('recovery')) - 0.05, T('aap', T('banaati')) - 0.05, off=1.0)
K(T('aap', T('recovery')) - 0.03, T('aap', T('banaati')) - 0.05, ['STUDYING?', '*MEMORY* FORMS IN SLEEP'], x=540, y=300, sizes=[120, 72], anim='slam', stagger=0.6)
K(T('aap', T('banaati')) - 0.03, T('aap', T('recharge')) - 0.05, ['FOCUS?', 'IT *RECHARGES* IN SLEEP'], x=540, y=1150, sizes=[120, 72], anim='slam', stagger=0.6)
B(4764, T('aap', T('recharge')) - 0.05, T('matlab', T('longevity')) - 0.05, off=1.0)
K(T('aap', T('recharge')) - 0.03, T('matlab', T('longevity')) - 0.05, ['LONGEVITY?', '*IMPOSSIBLE* WITHOUT SLEEP'], x=540, y=300, sizes=[120, 72], anim='slam', stagger=0.6)
K(T('matlab', T('longevity')) - 0.03, T('sleep', T('barbaadi')) - 0.05, ['SLEEP IS', '~NOT WASTED TIME~'], x=540, y=300, sizes=[110, 90], anim='rise', stagger=0.6)
Bh(T('investment') - 0.1, T('aapke', T('investment')) - 0.05, 'INVESTMENT', size=230, color=G)
S.add({'type': 'chips', 't0': T('aapke', T('investment')) - 0.05, 't1': T('isliye') - 0.05, 'y': 220, 'items': [
    {'t': T('dimaag', T('investment')), 'text': 'Your brain'}, {'t': T('body', T('investment')), 'text': 'Your body'},
    {'t': T('zindagi', T('investment')), 'text': 'Your life'}, {'t': T('badi'), 'text': '*The biggest investment*'}]})
K(T('isliye') - 0.03, T('toh', T('aati')) - 0.05, ['THAT\'S WHY', 'YOUR BODY *NEEDS* IT'], x=540, y=300, sizes=[100, 100], anim='rise', stagger=1.4)
# ---------------- the series
q0 = T('toh', T('aati')) - 0.08; q1 = T('reel') - 0.08
S.card(q0, q1)
S.add({'type': 'checklist', 't0': q0, 't1': q1, 'y': 170, 'title': 'The sleep series', 'items': [
    {'t': T('kaise', T('series')), 'text': 'How *sleep works*', 'mark': 'check'}, {'t': T('bigadta'), 'text': 'What makes it *worse*', 'mark': 'check'},
    {'t': T('fix'), 'text': 'How to *fix it*', 'mark': 'check'}]})
K(T('reel') - 0.03, T('kyunki') - 0.05, ['SAVE IT.', 'FOLLOW.', '*SEND IT TO FAMILY.*'], x=540, y=280, sizes=[110, 110, 80], anim='slam', stagger=0.9)
K(T('kyunki') - 0.03, T('aur', T('kyunki')) - 0.05, ['THIS SERIES CAN', '*CHANGE YOUR LIFE*'], x=540, y=300, sizes=[84, 100], anim='rise', stagger=1.0)
K(T('aur', T('kyunki')) - 0.03, T('toh', T('protocol')) - 0.05, ['MY HEALTH PROTOCOL:', 'SLEEP IS *#1*'], x=540, y=300, sizes=[80, 130], anim='slam', stagger=1.4)
K(T('toh', T('protocol')) - 0.03, T('toh', T('samajhna')) - 0.05, ['SLEEP PROBLEMS?', 'LEARN THE *SCIENCE*'], x=540, y=300, sizes=[96, 104], anim='rise', stagger=1.0)
cta = T('toh', T('samajhna')) - 0.05
S.add({'type': 'cta', 't0': cta, 't1': D + 2, 'y': 980, 'kicker': 'Sleep series: episode 1', 'title': 'Sleep is<br>*an investment*', 'sub': 'My job was to bring you the science. The decision is yours.', 'button': 'FOLLOW', 'hideCaps': True})
S.punch(cta, 0.06, 99)
S.alt_zoom([1.0, 1.22, 1.08, 1.32]); S.cam['faceY'] = 0.40; S.cam['grain'] = 4
S.cam['card'] = {'rect': [80, 1010, 920, 800], 'r': 44, 'scale': 1.1, 'faceY': 0.5}
caps = S.captions(hl_pats=[r'sleep', r'neend', r'sone', r'barbaad', r'dimaag', r'brain', r'boodhe?', r'boodha', r'saal', r'134', r'neuroscience', r'study',
                           r'physically', r'ageing', r'productive', r'ghante', r'sattaais', r'hazaar', r'gap', r'30', r'38', r'ohsu', r'smoking', r'death',
                           r'gym', r'recovery', r'memory', r'focus', r'recharge', r'longevity', r'investment', r'series', r'save', r'follow', r'protocol', r'science'])
S.save(caps, cta_t=cta, hold=1.0, brand={'text': 'Fit<b>Finfluencer</b>', 't0': 3.0, 't1': cta})
