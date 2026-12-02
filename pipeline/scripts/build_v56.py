import sys
from spec_lib2 import Spec
import reel_svg as RS
S = Spec(sys.argv[1], 'v56', mood='serious'); T, TE = S.T, S.TE
D = S.tl['dur']; G = '#37F59B'; R = '#FF4D5E'; Y = '#FFC53D'; K = S.kin; Bh = S.behind; B = S.broll
def anim(t0, t1, html, y=150, x=90, w=900):
    S.fx('whoosh_soft', t0 - 0.05, -17)
    return S.add({'type': 'anim', 't0': t0, 't1': t1, 'x': x, 'y': y, 'w': w, 'html': html}, sfx=False)

# ---------------- hook
K(0.05, T('toh') - 0.05, ['STRUGGLING WITH', '*PSORIASIS?*'], x=540, y=300, sizes=[90, 140], anim='slam', stagger=0.9)
K(T('toh') - 0.03, T('aapke') - 0.05, ['LISTEN', '*CAREFULLY*'], x=540, y=300, sizes=[110, 120], anim='rise', stagger=0.5)
K(T('aapke') - 0.03, T('india') - 0.05, ['YOUR KITCHEN IS SETTING', 'YOUR SKIN *ON FIRE*'], x=540, y=300, sizes=[76, 110], anim='slam', stagger=2.0)
# ---------------- the Indian day
B(5078, T('india') - 0.05, T('naashte') - 0.05, off=1.0)
K(T('india') - 0.03, T('naashte') - 0.05, ['MORNING CHAI', '+ *SUGAR*'], x=540, y=300, sizes=[100, 130], anim='slam', stagger=1.2)
B(43903, T('naashte') - 0.05, T('phir', T('bread')) - 0.05, off=2.0)
K(T('naashte') - 0.03, T('phir', T('bread')) - 0.05, ['BREAKFAST:', '*MAIDA* (WHITE BREAD)'], x=540, y=300, sizes=[96, 90], anim='slam', stagger=0.8)
B(43030, T('phir', T('bread')) - 0.05, T('jab', T('refined')) - 0.05, off=1.0)
K(T('phir', T('bread')) - 0.03, T('jab', T('refined')) - 0.05, ['PARATHAS.', 'ALL IN *REFINED OIL*'], x=540, y=300, sizes=[110, 96], anim='slam', stagger=1.3)
K(T('jab', T('refined')) - 0.03, T('ye', T('cheezein', T('pakode'))) - 0.05, ['EVENING:', '*PAKODE, SAMOSA*'], x=540, y=300, sizes=[96, 110], anim='slam', stagger=1.0)
K(T('ye', T('cheezein', T('pakode'))) - 0.03, T('aur', T('factory')) - 0.05, ['AN INFLAMMATION', '*FACTORY*'], x=540, y=300, sizes=[96, 160], anim='slam', stagger=1.4)
K(T('aur', T('factory')) - 0.03, T('samjho') - 0.05, ['ATTACKING', 'YOUR *SKIN*'], x=540, y=300, sizes=[110, 150], anim='rise', stagger=2.0)
# ---------------- sugar -> insulin -> cytokines -> skin
f0 = T('samjho') - 0.08; f1 = T('jab', T('il.?23')) - 0.08
S.card(f0, f1)
fn = [{'t': T('refined') - 0.1, 'x': 500, 'y': 50, 'text': 'Refined *sugar*'}, {'t': T('spike') - 0.3, 'x': 500, 'y': 180, 'text': '*Insulin* spike'},
      {'t': T('inflammatory') - 0.1, 'x': 500, 'y': 310, 'text': 'Inflammatory *cytokines* up'}, {'t': T('il.?17') - 0.1, 'x': 500, 'y': 440, 'text': '*IL-17, IL-23*'},
      {'t': T('attack', T('il.?23')) - 0.2, 'x': 500, 'y': 580, 'text': 'SKIN UNDER ATTACK', 'target': True}]
fw = [{'t': T('spike') - 0.5, 'd': 'M 500 92 L 500 138'}, {'t': T('inflammatory') - 0.4, 'd': 'M 500 222 L 500 268'},
      {'t': T('il.?17') - 0.4, 'd': 'M 500 352 L 500 398'}, {'t': T('attack', T('il.?23')) - 0.5, 'd': 'M 500 482 L 500 532'}]
S.add({'type': 'flow', 't0': f0, 't1': f1, 'y': 130, 'w': 1000, 'h': 660, 'nodes': fn, 'wires': fw})
# ---------------- refined oil: omega-6
B(43030, T('jab', T('il.?23')) - 0.05, T('omega.?6') - 0.05, off=5.0)
K(T('jab', T('il.?23')) - 0.03, T('omega.?6') - 0.05, ['REFINED OIL.', 'ANYTHING *FRIED*'], x=540, y=300, sizes=[110, 110], anim='slam', stagger=1.6)
K(T('omega.?6') - 0.03, T('matlab', T('omega.?6')) - 0.05, ['OMEGA-6:', '*PRO-INFLAMMATORY*'], x=540, y=300, sizes=[110, 96], anim='slam', stagger=1.0)
K(T('matlab', T('omega.?6')) - 0.03, T('aur', T('badh', T('omega.?6'))) - 0.05, ['ADDS *FUEL*', 'TO THE *FIRE*'], x=540, y=300, sizes=[120, 120], anim='rise', stagger=0.8)
# ---------------- maida -> gut -> immune -> skin
B(42464, T('aur', T('badh', T('omega.?6'))) - 0.05, T('gut', T('maida', T('omega.?6'))) - 0.05, off=0.5)
K(T('aur', T('badh', T('omega.?6'))) - 0.03, T('gut', T('maida', T('omega.?6'))) - 0.05, ['MAIDA:', '*REFINED FLOUR*'], x=540, y=300, sizes=[110, 100], anim='slam', stagger=0.8)
g0 = T('gut', T('maida', T('omega.?6'))) - 0.08; g1 = T('ye', T('bigdi')) - 0.08
S.card(g0, g1)
S.add({'type': 'chain', 't0': g0, 't1': g1, 'y': 150, 'title': 'Maida and your gut', 'show': 4, 'items': [
    {'t': g0 + 0.1, 'text': 'Bad for your *gut*'}, {'t': T('microbes'), 'text': '*Gut microbes* harmed', 'st': 'down', 'stc': 'red'},
    {'t': T('70%'), 'text': '*70%* of your immune system is in the gut'}, {'t': T('bigda'), 'text': 'Gut down = *immune system down*', 'st': 'down', 'stc': 'red'},
    {'t': T('bigdi'), 'text': 'Immune system down = *skin down*', 'st': 'down', 'stc': 'red'}]})
K(T('ye', T('bigdi')) - 0.03, (T('indian') - 0.25) - 0.05, ['A *BIG TRIGGER*', 'FOR PSORIASIS'], x=540, y=300, sizes=[120, 90], anim='slam', stagger=0.9)
# ---------------- the daily menu
m0 = (T('indian') - 0.25) - 0.08; m1 = T('aap', T('kharaab', T('menu'))) - 0.08
S.card(m0, m1)
S.add({'type': 'checklist', 't0': m0, 't1': m1, 'y': 170, 'title': 'The daily Indian menu', 'items': [
    {'t': T('chai', m0), 'text': 'Chai + *biscuits*', 'mark': 'x'}, {'t': T('bread', m0), 'text': '*White bread*', 'mark': 'x'},
    {'t': T('samosa', m0), 'text': '*Samosa, pakodi*', 'mark': 'x'}, {'t': T('daily', T('pakodi')), 'text': 'Every *single day*', 'mark': 'x'}]})
K(T('aur', T('daily', T('pakodi'))) - 0.05, m1, ['MAKING YOUR SKIN WORSE'], x=540, y=860, sizes=[52], font='oswald', anim='rise', fit=1000)
K(T('aap', T('kharaab', T('menu'))) - 0.03, T('uc') - 0.05, ['"THIS ISN\'T', '*HURTING ME*"'], x=540, y=300, sizes=[110, 110], anim='rise', stagger=1.2)
# ---------------- UC Davis
u0 = T('uc') - 0.08; u1 = T('ek', T('weight')) - 0.08
S.card(u0, u1)
anim(u0, u1, RS.study_card(u0 + 0.1, 'UC DAVIS RESEARCH', 'HIGH FAT + SUGAR', ['A Western-style diet drove', 'skin inflammation (mouse study)'], T('skin', u0) - 0.2), y=170)
K(T('isi', u0) - 0.05, u1, ['AND *WEIGHT GAIN*'], x=540, y=860, sizes=[56], font='oswald', anim='rise', fit=1000)
# ---------------- patient survey: 52% got relief
s0 = T('ek', T('weight')) - 0.03
K(s0, T('71%') - 0.05, ['ANOTHER STUDY'], x=540, y=330, sizes=[110], anim='slam')
K(T('71%') - 0.03, T('52%') - 0.05, ['PSORIASIS PATIENTS', 'WHO *CHANGED THEIR DIET*'], x=540, y=300, sizes=[84, 90], anim='rise', stagger=0.6)
K(T('52%') - 0.03, T('sirf', T('raahat')) - 0.05, ['52%'], x=540, y=230, sizes=[300], font='anton', anim='slam', color=G)
K(T('52%') + 0.6, T('sirf', T('raahat')) - 0.05, ['MORE THAN HALF', 'GOT *RELIEF*'], x=540, y=560, sizes=[70, 90], anim='rise', stagger=1.6)
K(T('sirf', T('raahat')) - 0.03, T('meri') - 0.05, ['JUST FOOD.', '*NO EXTRA MEDICINE.*'], x=540, y=300, sizes=[120, 90], anim='slam', stagger=1.0)
# ---------------- my mother
K(T('meri') - 0.03, T('hum', T('meri')) - 0.05, ['MY MOTHER HAD', '*PSORIASIS* ON HER FEET'], x=540, y=300, sizes=[96, 80], anim='slam', stagger=0.8)
S.add({'type': 'chips', 't0': T('hum', T('meri')) - 0.05, 't1': T('toh', T('roz', T('meri'))) - 0.05, 'y': 220, 'items': [
    {'t': T('up'), 'text': 'From *UP*'}, {'t': T('ghee', T('meri')), 'text': '*Ghee*, butter'}, {'t': T('paraatha'), 'text': '*Parathas*'},
    {'t': T('meetha'), 'text': '*Sweets*, every day'}]})
K(T('toh', T('roz', T('meri'))) - 0.03, T('pyaar') - 0.05, ['THEN I DID', 'THE *RESEARCH*'], x=540, y=300, sizes=[96, 110], anim='rise', stagger=0.8)
K(T('pyaar') - 0.03, T('wo', T('pooriyan')) - 0.05, ['FOOD MADE', 'WITH *LOVE*...'], x=540, y=300, sizes=[96, 130], anim='rise', stagger=0.9)
K(T('wo', T('pooriyan')) - 0.03, T('aur', T('zeher', T('mummy'))) - 0.05, ['...WAS *POISON*', 'FOR HER'], x=540, y=300, sizes=[120, 96], anim='slam', stagger=0.8)
K(T('aur', T('zeher', T('mummy'))) - 0.03, T('jab', T('rakha')) - 0.05, ['FIRE IN HER BODY.', 'IMMUNE SYSTEM *WRECKED*'], x=540, y=300, sizes=[90, 90], anim='slam', stagger=2.4)
c0 = T('jab', T('rakha')) - 0.08; c1 = T('aur', T('lagi')) - 0.08
S.card(c0, c1)
S.add({'type': 'checklist', 't0': c0, 't1': c1, 'y': 170, 'title': 'What I changed for my mother', 'items': [
    {'t': T('sugar', c0), 'text': 'Cut the *sugar*', 'mark': 'check'}, {'t': T('tel', c0), 'text': 'Stopped *fried food*', 'mark': 'check'},
    {'t': T('haldi', c0), 'text': '*Haldi doodh* every day', 'mark': 'check'}]})
K(T('teen') - 0.05, c1, ['3 WEEKS: THE CRACKS STARTED HEALING'], x=540, y=860, sizes=[50], font='oswald', anim='rise', fit=1000)
K(T('aur', T('lagi')) - 0.03, T('psoriasis', T('jaadu')) - 0.05, ['NOT ~MAGIC~'], x=540, y=330, sizes=[150], anim='slam')
# ---------------- no cure, but control
K(T('psoriasis', T('jaadu')) - 0.03, T('treatment', T('hota')) - 0.05, ['PSORIASIS HAS', '*NO CURE*'], x=540, y=300, sizes=[96, 150], anim='slam', stagger=0.9)
K(T('treatment', T('hota')) - 0.03, T('achhe', T('control')) - 0.05, ['BUT YOU CAN', '*CONTROL* IT'], x=540, y=300, sizes=[96, 150], anim='rise', stagger=2.0)
S.add({'type': 'chips', 't0': T('achhe', T('control')) - 0.05, 't1': T('ab', T('flare')) - 0.05, 'y': 220, 'items': [
    {'t': T('khaane', T('control')), 'text': 'Good *food*'}, {'t': T('exercise'), 'text': '*Exercise*'}, {'t': T('meditation'), 'text': '*Meditation*'},
    {'t': T('flare'), 'text': 'Fewer *flare-ups*'}]})
# ---------------- what to eat
e0 = T('ab', T('flare')) - 0.08; e1 = T('aur', T('rahegi')) - 0.08
e2 = T('aur', T('dahi')) - 0.08
S.card(e0, e2)
S.add({'type': 'checklist', 't0': e0, 't1': e2, 'y': 150, 'title': 'What to eat', 'cls': 'dense', 'items': [
    {'t': T('haldi', e0), 'text': '*Haldi* (curcumin): calms inflammation', 'mark': 'check'}, {'t': T('roz', T('curcumin')), 'text': '*Haldi doodh* daily', 'mark': 'check'},
    {'t': T('omega.?3'), 'text': '*Omega-3*: walnuts, flaxseed, fish', 'mark': 'check'},
    {'t': T('green'), 'text': '*Greens*: palak, lauki, tori, karela', 'mark': 'check'},
    {'t': T('dahi'), 'text': '*Dahi* for your gut', 'mark': 'check'}]})
K(T('aur', T('dahi')) - 0.03, e1, ['GOOD GUT = GOOD IMMUNITY', '= *GOOD SKIN*'], x=540, y=300, sizes=[70, 110], anim='rise', stagger=1.4)
K(T('aur', T('rahegi')) - 0.03, T('main', T('jaaye')) - 0.05, ['ONE SIMPLE RULE:', '~PACKETS. FRIED FOOD.~'], x=540, y=300, sizes=[90, 96], anim='slam', stagger=1.2)
# ---------------- home food is not the problem
K(T('main', T('jaaye')) - 0.03, T('hamari') - 0.05, ['HOME FOOD IS', '*NOT* THE PROBLEM'], x=540, y=300, sizes=[100, 100], anim='rise', stagger=2.2)
p0 = T('hamari') - 0.08; p1 = T('main', T('maida', T('hamari'))) - 0.08
S.card(p0, p1)
S.add({'type': 'checklist', 't0': p0, 't1': p1, 'y': 150, 'title': 'Where the problem starts', 'cls': 'dense', 'items': [
    {'t': T('roti', p0), 'text': '*Roti, daal, sabzi*: good', 'mark': 'check'},
    {'t': T('refined', p0), 'text': '*Refined oil* in everything', 'mark': 'x'}, {'t': T('fry', p0), 'text': '*Fried* everything', 'mark': 'x'},
    {'t': T('cheeni', p0), 'text': '*Sugar* in everything', 'mark': 'x'}, {'t': T('maida', p0), 'text': '*Maida* in everything', 'mark': 'x'}]})
# ---------------- the claim
K(T('main', T('maida', T('hamari'))) - 0.03, T('main', T('daave') + 0.5) - 0.05, ['CHANGE YOUR FOOD.', 'CONTROL UP TO *HALF*'], x=540, y=300, sizes=[96, 104], anim='slam', stagger=2.4)
K(T('main', T('daave') + 0.5) - 0.03, T('kyunki', T('control', T('daave'))) - 0.05, ['NOT A ~CURE~.', '*CONTROL.*'], x=540, y=300, sizes=[110, 150], anim='slam', stagger=1.0)
K(T('kyunki', T('control', T('daave'))) - 0.03, T('mera', T('uspe')) - 0.05, ['FOOD COMES', '*BEFORE MEDICINE*'], x=540, y=300, sizes=[100, 100], anim='rise', stagger=0.6)
cta = T('mera', T('uspe')) - 0.05
S.add({'type': 'cta', 't0': cta, 't1': D + 2, 'y': 980, 'kicker': 'Psoriasis + your kitchen', 'title': 'Fix your plate,<br>*calm your skin*', 'sub': 'My job was to bring you the science. The decision is yours.', 'button': 'FOLLOW', 'hideCaps': True})
S.punch(cta, 0.06, 99)
S.alt_zoom([1.0, 1.22, 1.08, 1.32]); S.cam['faceY'] = 0.40; S.cam['grain'] = 4
S.cam['card'] = {'rect': [80, 1010, 920, 800], 'r': 44, 'scale': 1.1, 'faceY': 0.5}
caps = S.captions(hl_pats=[r'psoriasis', r'kitchen', r'chamdi', r'aag', r'cheeni', r'sugar', r'maida', r'bread', r'paraathe', r'refined', r'oil', r'pakode', r'samosa',
                           r'inflammation', r'factory', r'attack', r'insulin', r'spike', r'cytokines', r'il.?17', r'il.?23', r'omega.?6', r'omega.?3', r'ghee', r'gut',
                           r'microbes', r'zeher', r'70%', r'immune', r'menu', r'biscuit', r'uc', r'davis', r'fat', r'weight', r'71%', r'52%', r'raahat', r'dawaai',
                           r'mummy', r'pairon', r'pyaar', r'haldi', r'doodh', r'daraarein', r'jaadu', r'cure', r'control', r'exercise', r'meditation', r'flare',
                           r'curcumin', r'akhrot', r'alsi', r'flaxseed', r'fish', r'paalak', r'karela', r'dahi', r'packet', r'tala', r'roti', r'daal', r'sabzi',
                           r'medicine', r'science'])
S.save(caps, cta_t=cta, hold=1.0, brand={'text': 'Fit<b>Finfluencer</b>', 't0': 3.0, 't1': cta})
