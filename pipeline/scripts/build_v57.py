import sys
from spec_lib2 import Spec
import reel_svg as RS
S = Spec(sys.argv[1], 'v57', mood='serious'); T, TE = S.T, S.TE
D = S.tl['dur']; G = '#37F59B'; R = '#FF4D5E'; Y = '#FFC53D'; K = S.kin; Bh = S.behind; B = S.broll
def anim(t0, t1, html, y=150, x=90, w=900):
    S.fx('whoosh_soft', t0 - 0.05, -17)
    return S.add({'type': 'anim', 't0': t0, 't1': t1, 'x': x, 'y': y, 'w': w, 'html': html}, sfx=False)

# ---------------- hook
K(0.05, T('lekin') - 0.05, ['FIX *ONE THING*', 'AND YOUR PSORIASIS CAN IMPROVE'], x=540, y=300, sizes=[130, 62], anim='slam', stagger=2.2)
K(T('lekin') - 0.03, T('normal') - 0.05, ['FIRST, UNDERSTAND HOW IT', '*FLARES & FADES*'], x=540, y=300, sizes=[70, 120], anim='rise', stagger=2.0)
# ---------------- the skin cell cycle: 28 days vs 3-5 days
k0 = T('normal') - 0.08; k1 = T('ab', T('thick')) - 0.08
S.card(k0, k1)
anim(k0, k1, RS.skin_cycle(k0 + 0.1, T('psoriasis', T('smooth')) - 0.1, step_n=1.5, t_count=T('28') - 0.2, t_note=T('kachche') - 0.1), y=120)
# ---------------- flare and remission
f0 = T('ab', T('thick')) - 0.08; f1 = T('ab', T('remission', T('khujli'))) - 0.08
S.card(f0, f1)
anim(f0, f1, RS.flare_wave(f0 + 0.1, t_flare=T('flare') - 0.1, t_rem=T('remission') - 0.1), y=120)
K(T('ab', T('remission', T('khujli'))) - 0.03, (T('answer') - 0.25) - 0.05, ['SO WHY DO', '*FLARES* HAPPEN?'], x=540, y=300, sizes=[96, 130], anim='slam', stagger=1.0)
K((T('answer') - 0.25) - 0.03, T('triggers') - 0.05, ['THE ANSWER:'], x=540, y=330, sizes=[120], anim='rise')
Bh(T('triggers') - 0.05, T('chaar', 85) - 0.05, 'TRIGGERS', size=230, color=R)
K(T('aur', T('triggers')) - 0.03, T('chaar', 85) - 0.05, ['THE BIGGEST ONES ARE', '*IN YOUR HANDS*'], x=540, y=1180, sizes=[60, 90], anim='rise', stagger=0.6)
K(T('chaar', 85) - 0.03, T('number') - 0.05, ['4 TRIGGERS.', 'PAY *ATTENTION*'], x=540, y=300, sizes=[120, 100], anim='slam', stagger=1.4)
# ---------------- #1 stress: the stress-flare loop
s0 = T('number') - 0.08; s1 = T('number', T('saalon')) - 0.08
S.card(s0, s1)
fn = [{'t': s0 + 0.1, 'x': 470, 'y': 50, 'text': '#1 *Stress*'}, {'t': T('cortisol') - 0.1, 'x': 470, 'y': 180, 'text': '*Cortisol* up'},
      {'t': T('immune') - 0.1, 'x': 470, 'y': 310, 'text': 'Immune system *disrupted*'}, {'t': T('t.?cells') - 0.1, 'x': 470, 'y': 440, 'text': '*T-cells* overreact'},
      {'t': T('flare', T('t.?cells')) - 0.1, 'x': 470, 'y': 580, 'text': 'FLARE', 'target': True}]
fw = [{'t': T('cortisol') - 0.4, 'd': 'M 470 92 L 470 138'}, {'t': T('immune') - 0.4, 'd': 'M 470 222 L 470 268'},
      {'t': T('t.?cells') - 0.4, 'd': 'M 470 352 L 470 398'}, {'t': T('flare', T('t.?cells')) - 0.5, 'd': 'M 470 482 L 470 532'},
      {'t': T('loop') - 0.3, 'd': 'M 640 580 C 960 560 960 70 690 50'}]
S.add({'type': 'flow', 't0': s0, 't1': s1, 'y': 130, 'w': 1000, 'h': 660, 'nodes': fn, 'wires': fw})
K(T('loop') - 0.2, s1, ['THE STRESS-FLARE LOOP'], x=540, y=860, sizes=[56], font='oswald', anim='rise', fit=1000)
# ---------------- #2 food
K(T('number', T('saalon')) - 0.03, T('sugar') - 0.05, ['#2', '*FOOD*'], x=540, y=300, sizes=[110, 150], anim='slam', stagger=0.4)
S.add({'type': 'chips', 't0': T('sugar') - 0.05, 't1': T('ye', T('food')) - 0.05, 'y': 220, 'items': [
    {'t': T('sugar'), 'text': '*Sugar*'}, {'t': T('refined'), 'text': '*Refined oil*'}, {'t': T('maida'), 'text': '*Maida*'}, {'t': T('fried'), 'text': '*Fried food*'}]})
K(T('ye', T('food')) - 0.03, T('number', T('attack')) - 0.05, ['MORE INFLAMMATORY', '*CYTOKINES*'], x=540, y=300, sizes=[84, 120], anim='rise', stagger=1.2)
K(T('wahi') - 0.05, T('number', T('attack')) - 0.05, ['THE SAME ONES THAT ATTACK YOUR SKIN'], x=540, y=1180, sizes=[50], font='oswald', anim='rise', fit=1000)
# ---------------- #3 infection: molecular mimicry
i0 = T('number', T('attack')) - 0.03
K(i0, T('bacteria') - 0.05, ['#3 INFECTION', 'ESPECIALLY *STREP THROAT*'], x=540, y=300, sizes=[110, 76], anim='slam', stagger=1.0)
c0 = T('bacteria') - 0.08; c1 = T('aur', T('lagta')) - 0.08
S.card(c0, c1)
S.add({'type': 'chain', 't0': c0, 't1': c1, 'y': 150, 'title': 'How strep throat triggers a flare', 'show': 4, 'items': [
    {'t': c0 + 0.1, 'text': 'Strep *bacteria protein*'}, {'t': T('protein', T('chamdi', c0)), 'text': 'Looks like *skin protein*'},
    {'t': T('confuse'), 'text': 'Immune system gets *confused*'}, {'t': T('attack', T('confuse')), 'text': 'It *attacks your skin*', 'st': 'up', 'stc': 'red'}]})
K(T('aur', T('lagta')) - 0.03, T('number', T('mimicry')) - 0.05, ['MOLECULAR', '*MIMICRY*'], x=540, y=300, sizes=[110, 150], anim='slam', stagger=0.9)
# ---------------- #4 skin damage: Koebner
K(T('number', T('mimicry')) - 0.03, T('koi') - 0.05, ['#4', '*SKIN DAMAGE*'], x=540, y=300, sizes=[110, 130], anim='slam', stagger=0.4)
S.add({'type': 'chips', 't0': T('koi') - 0.05, 't1': T('kyunki', T('sunburn')) - 0.05, 'y': 220, 'items': [
    {'t': T('chot'), 'text': 'An *injury*'}, {'t': T('scratch'), 'text': 'A *scratch*'}, {'t': T('cut'), 'text': 'A *cut*'}, {'t': T('sunburn'), 'text': '*Sunburn*'}]})
K(T('kyunki', T('sunburn')) - 0.03, T('ab', T('effect')) - 0.05, ['THE', '*KOEBNER EFFECT*'], x=540, y=300, sizes=[100, 130], anim='slam', stagger=0.5)
# ---------------- how remission comes
r0 = T('ab', T('effect')) - 0.08; r1 = T('t.?cells', T('aaraam')) - 0.08
S.card(r0, r1)
S.add({'type': 'checklist', 't0': r0, 't1': r1, 'y': 150, 'title': 'How remission comes', 'cls': 'dense', 'items': [
    {'t': T('trigger', r0), 'text': 'Cut the *triggers*', 'mark': 'check'}, {'t': T('stress', r0), 'text': 'Manage *stress*', 'mark': 'check'},
    {'t': T('khaana', r0), 'text': 'Fix your *food*', 'mark': 'check'}, {'t': T('gut', r0), 'text': 'Fix your *gut health*', 'mark': 'check'},
    {'t': T('immune', r0), 'text': 'Immune system *calms down*', 'mark': 'check'}]})
q0 = T('t.?cells', T('aaraam')) - 0.08; q1 = T('meri') - 0.08
S.card(q0, q1)
S.add({'type': 'chain', 't0': q0, 't1': q1, 'y': 150, 'title': 'Inside your skin', 'show': 4, 'items': [
    {'t': q0 + 0.1, 'text': '*T-cells* less active', 'st': 'down', 'stc': 'green'}, {'t': T('cytokines', q0), 'text': '*Cytokines* fall', 'st': 'down', 'stc': 'green'},
    {'t': T('wapas', q0), 'text': 'Back to the *28-day cycle*'}, {'t': T('patches', q0), 'text': 'Patches *fade*'}]})
# ---------------- my mother
K(T('meri') - 0.03, T('tab', T('samjha')) - 0.05, ['SAME WITH', 'MY *MOTHER*'], x=540, y=300, sizes=[100, 130], anim='slam', stagger=0.6)
S.add({'type': 'chips', 't0': T('tab', T('samjha')) - 0.05, 't1': T('toh', T('tareeke', T('treatment'))) - 0.05, 'y': 220, 'items': [
    {'t': T('khaana', T('samjha')), 'text': 'Changed her *food*'}, {'t': T('stress', T('samjha')), 'text': 'Managed *stress*'},
    {'t': T('treatment'), 'text': 'Proper *treatment*'}]})
K(T('toh', T('tareeke', T('treatment'))) - 0.03, T('cure') - 0.05, ['*REMISSION*'], x=540, y=330, sizes=[150], anim='slam')
K(T('cure') - 0.03, T('aur', T('real')) - 0.05, ['NOT A ~CURE~.', '*REAL CONTROL.*'], x=540, y=300, sizes=[110, 120], anim='slam', stagger=1.6)
K(T('aur', T('real')) - 0.03, T('psoriasis', T('possible')) - 0.05, ['AND IT\'S', '*POSSIBLE*'], x=540, y=300, sizes=[100, 150], anim='rise', stagger=0.4)
w0 = T('psoriasis', T('possible')) - 0.08; w1 = T('is', T('theek')) - 0.08
S.card(w0, w1)
anim(w0, w1, RS.flare_wave(w0 + 0.1, head='YOU CONTROL THE CYCLE', t_flare=T('flare', w0) - 0.1, t_rem=T('remission', w0) - 0.1, t_you=T('haath', w0) - 0.1), y=120)
# ---------------- share
K(T('is', T('theek')) - 0.03, T('aur', T('zaroorat')) - 0.05, ['SAVE IT.', '*SEND IT TO SOMEONE WHO NEEDS IT*'], x=540, y=300, sizes=[120, 66], anim='slam', stagger=0.7)
K(T('aur', T('zaroorat')) - 0.03, T('mera') - 0.05, ['NEXT FLARE?', '*WATCH THIS AGAIN*'], x=540, y=300, sizes=[110, 110], anim='rise', stagger=2.2)
cta = T('mera') - 0.05
S.add({'type': 'cta', 't0': cta, 't1': D + 2, 'y': 980, 'kicker': 'Psoriasis: flare and remission', 'title': 'The cycle is<br>*in your hands*', 'sub': 'My job was to bring you the science. The decision is yours.', 'button': 'FOLLOW', 'hideCaps': True})
S.punch(cta, 0.06, 99)
S.alt_zoom([1.0, 1.22, 1.08, 1.32]); S.cam['faceY'] = 0.40; S.cam['grain'] = 4
S.cam['card'] = {'rect': [80, 1010, 920, 800], 'r': 44, 'scale': 1.1, 'faceY': 0.5}
caps = S.captions(hl_pats=[r'psoriasis', r'control', r'skin', r'cells', r'28', r'basal', r'layer', r'smooth', r'cycle', r'teen', r'chaar', r'paanch', r'tezi',
                           r'kachche', r'safed', r'papdi', r'laal', r'patches', r'thick', r'dry', r'flare', r'remission', r'bhadakti', r'khujli', r'shaant', r'fade',
                           r'triggers?', r'haath', r'stress', r'cortisol', r'immune', r't.?cells', r'overreactive', r'loop', r'saalon', r'khaana', r'sugar',
                           r'refined', r'oil', r'maida', r'fried', r'cytokines', r'attack', r'infection', r'strep', r'throat', r'bacteria', r'protein', r'confuse',
                           r'molecular', r'mimicry', r'damage', r'chot', r'scratch', r'cut', r'sunburn', r'koebner', r'gut', r'aaraam', r'mummy', r'treatment',
                           r'cure', r'real', r'possible', r'save', r'share', r'science'])
S.save(caps, cta_t=cta, hold=1.0, brand={'text': 'Fit<b>Finfluencer</b>', 't0': 3.0, 't1': cta})
