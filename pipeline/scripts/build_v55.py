import sys
from spec_lib2 import Spec
S = Spec(sys.argv[1], 'v55', mood='serious'); T, TE = S.T, S.TE
D = S.tl['dur']; G = '#37F59B'; R = '#FF4D5E'; Y = '#FFC53D'; K = S.kin; Bh = S.behind; B = S.broll
CM = '../stock/commons/'

# ---------------- hook: the DM
B(144, 0.2, T('sochiye') - 0.05, off=0.5)
K(0.05, T('kyunki') - 0.05, ['"I CAN\'T WRITE *PSORIASIS*', 'IN THE COMMENTS"'], x=540, y=300, sizes=[76, 76], anim='slam', stagger=0.9)
K(T('kyunki') - 0.03, T('sochiye') - 0.05, ['"WHAT IF', 'SOMEONE *SEES IT*?"'], x=540, y=300, sizes=[96, 96], anim='rise', stagger=0.8)
K(T('sochiye') - 0.03, T('sharam') - 0.05, ['HOW FAR WOULD YOU GO', 'TO *HIDE* A DISEASE?'], x=540, y=300, sizes=[76, 96], anim='rise', stagger=1.2)
Bh(T('sharam') - 0.05, T('aur', T('sharam')) - 0.05, 'SHAME', size=300, color=R)
K(T('aur', T('sharam')) - 0.03, T('log', T('dunga')) - 0.05, ['NOT ONE DM.', '*HUNDREDS.*'], x=540, y=300, sizes=[96, 150], anim='slam', stagger=1.4)
S.add({'type': 'chips', 't0': T('log', T('dunga')) - 0.05, 't1': T('itne') - 0.05, 'y': 220, 'items': [
    {'t': T('kya', T('chhup')), 'text': '"Is this psoriasis?"'}, {'t': T('kaise'), 'text': '"How will it get better?"'},
    {'t': T('main', T('kaise')), 'text': '"I can\'t tell anyone"'}, {'t': T('gandagi'), 'text': '"Family says it\'s *dirt*"'}]})
K(T('itne') - 0.03, T('ek', T('itne')) - 0.05, ['SO MANY DMs', 'YOU WOULDN\'T *BELIEVE IT*'], x=540, y=300, sizes=[96, 76], anim='rise', stagger=0.9)
# ---------------- 77% hide it
K(T('ek', T('itne')) - 0.03, T('duniya') - 0.05, ['77%'], x=540, y=230, sizes=[300], font='anton', anim='slam', color=Y)
K(T('77%') + 0.6, T('duniya') - 0.05, ['OF PSORIASIS PATIENTS', '*HIDE THEIR CONDITION*'], x=540, y=560, sizes=[60, 70], anim='rise', stagger=0.9)
S.add({'type': 'chips', 't0': T('duniya') - 0.05, 't1': T('ab', T('bachchon')) - 0.05, 'y': 220, 'items': [
    {'t': T('duniya'), 'text': 'From the *world*'}, {'t': T('doston'), 'text': 'From *friends*'}, {'t': T('family'), 'text': 'From *family*'},
    {'t': T('bachchon'), 'text': 'From their own *kids*'}]})
# ---------------- the #1 driver of depression: stigma
K(T('ab', T('bachchon')) - 0.03, T('ye', T('hai', T('reason'))) - 0.05, ['IN PSORIASIS, THE #1', 'DRIVER OF *DEPRESSION* IS...'], x=540, y=300, sizes=[76, 76], anim='rise', stagger=1.8)
c0 = T('ye', T('hai', T('reason'))) - 0.08; c1 = T('matlab', T('predictor')) - 0.08
S.card(c0, c1)
S.add({'type': 'checklist', 't0': c0, 't1': c1, 'y': 170, 'title': 'What drives depression in psoriasis?', 'items': [
    {'t': T('bimaari', c0), 'text': 'How big the disease is', 'mark': 'x'}, {'t': T('patches'), 'text': 'How big the patches are', 'mark': 'x'},
    {'t': T('stigma'), 'text': '*Stigma*: the shame', 'mark': 'check'}]})
K(T('predictor') - 0.4, c1, ['THE BIGGEST PREDICTOR OF DEPRESSION'], x=540, y=860, sizes=[48], font='oswald', anim='rise', fit=1000)
K(T('matlab', T('predictor')) - 0.03, T('aur', T('rakhi')) - 0.05, ['THE DISEASE', 'ISN\'T THAT ~BIG~'], x=540, y=300, sizes=[96, 110], anim='rise', stagger=0.9)
K(T('aur', T('rakhi')) - 0.03, (T('ke', T('deta')) - 0.4) - 0.05, ['PEOPLE\'S *REACTIONS*', 'BREAK YOU MORE'], x=540, y=300, sizes=[96, 96], anim='slam', stagger=1.2)
B(4701, (T('ke', T('deta')) - 0.4) - 0.05, T('kaise', T('reaction')) - 0.05, off=0.6)
K((T('ke', T('deta')) - 0.4) - 0.03, T('kaise', T('reaction')) - 0.05, ['TAUNTS. STARES.', 'THAT\'S WHAT *HURTS*'], x=540, y=300, sizes=[110, 96], anim='slam', stagger=1.6)
K(T('kaise', T('reaction')) - 0.03, T('log', T('nahi', T('haath'))) - 0.05, ['WHO GETS TO', '*DEFINE* YOU?'], x=540, y=300, sizes=[96, 130], anim='rise', stagger=0.8)
K(T('log', T('nahi', T('haath'))) - 0.03, T('aur', T('jaaye')) - 0.05, ['"SIT AWAY FROM ME,', 'IT MIGHT ~SPREAD~"'], x=540, y=300, sizes=[84, 96], anim='rise', stagger=1.2)
# ---------------- shame -> stress -> cortisol -> immune -> flares
K(T('aur', T('jaaye')) - 0.03, T('sharam', T('khatarnaak')) - 0.05, ['THE MOST', '*DANGEROUS* PART'], x=540, y=300, sizes=[96, 120], anim='slam', stagger=0.6)
f0 = T('sharam', T('khatarnaak')) - 0.08; f1 = T('toh', T('literally')) - 0.08
S.card(f0, f1)
fn = [{'t': f0 + 0.1, 'x': 500, 'y': 50, 'text': '*Shame*'}, {'t': T('stress', f0) - 0.1, 'x': 500, 'y': 185, 'text': '*Stress*'},
      {'t': T('cortisol') - 0.1, 'x': 500, 'y': 320, 'text': '*Cortisol* rises'}, {'t': T('immune') - 0.1, 'x': 500, 'y': 455, 'text': 'Immune system *overreacts*'},
      {'t': T('flare') - 0.1, 'x': 500, 'y': 600, 'text': 'FLARE-UPS', 'target': True}]
fw = [{'t': T('stress', f0) - 0.4, 'd': 'M 500 92 L 500 142'}, {'t': T('cortisol') - 0.4, 'd': 'M 500 227 L 500 277'},
      {'t': T('immune') - 0.4, 'd': 'M 500 362 L 500 412'}, {'t': T('flare') - 0.4, 'd': 'M 500 497 L 500 552'}]
S.add({'type': 'flow', 't0': f0, 't1': f1, 'y': 130, 'w': 1000, 'h': 680, 'nodes': fn, 'wires': fw})
K(T('matlab', T('flare')) - 0.05, f1, ['YOUR SHAME MAKES IT WORSE'], x=540, y=880, sizes=[50], font='oswald', anim='rise', fit=1000)
K(T('toh', T('literally')) - 0.03, T('meri') - 0.05, ['SHAME ISN\'T JUST AN EMOTION.', 'IT\'S A *BIOLOGICAL TRIGGER*'], x=540, y=300, sizes=[64, 80], anim='rise', stagger=1.9)
# ---------------- mom's story
m0 = T('meri') - 0.08; m1 = T('rishtedaar') - 0.08
S.card(m0, m1)
S.add({'type': 'photo', 't0': m0, 't1': m1, 'x': 140, 'y': 160, 'w': 800, 'h': 680, 'src': CM + 'Psoriasis_on_elbow.jpg', 'fit': 'cover',
       'label': 'Psoriasis: dry, scaly skin patches', 'credit': 'Haley Otman, CC BY 3.0'})
K(T('rishtedaar') - 0.03, T('sandal') - 0.05, ['RELATIVES CAME OVER:', 'MOM *HID HER FEET*'], x=540, y=300, sizes=[76, 100], anim='rise', stagger=0.9)
K(T('sandal') - 0.03, T('log', T('joote')) - 0.05, ['NO SANDALS.', 'SHOES OFF *BEFORE* THE TEMPLE'], x=540, y=300, sizes=[110, 64], anim='slam', stagger=0.9)
K(T('log', T('joote')) - 0.03, T('mummy', T('jaayega')) - 0.05, ['"IT\'S DIRT. USE A CREAM."', '"IT\'LL ~SPREAD~ IF YOU TOUCH IT"'], x=540, y=300, sizes=[70, 62], anim='rise', stagger=1.4)
K(T('mummy', T('jaayega')) - 0.03, T('jab', T('socho')) - 0.05, ['YEARS WITHOUT TREATMENT.', 'SHE DIDN\'T EVEN *TELL ME*'], x=540, y=300, sizes=[70, 80], anim='rise', stagger=1.6)
B(4773, T('jab', T('socho')) - 0.05, T('aaj') - 0.05, off=0.6)
K(T('jab', T('socho')) - 0.03, T('aaj') - 0.05, ['SO I STARTED', '*READING THE RESEARCH*'], x=540, y=300, sizes=[96, 76], anim='rise', stagger=2.5)
K(T('aaj') - 0.03, T('toh', T('pareshaan')) - 0.05, ['SOMEONE IN YOUR HOME', 'IS *DEALING WITH THIS*'], x=540, y=300, sizes=[80, 80], anim='rise', stagger=1.4)
K(T('toh', T('pareshaan')) - 0.03, T('psoriasis', T('suniyega')) - 0.05, ['LISTEN', '*CAREFULLY*'], x=540, y=300, sizes=[110, 140], anim='slam', stagger=1.5)
# ---------------- not contagious, autoimmune, not your fault
K(T('psoriasis', T('suniyega')) - 0.05, T('ye', T('phailta')) - 0.05, ['PSORIASIS IS', '^NOT CONTAGIOUS^'], x=540, y=300, sizes=[90, 120], anim='slam', stagger=0.8)
a0 = T('ye', T('phailta')) - 0.08; a1 = T('ye', T('attack')) - 0.08
S.card(a0, a1)
S.add({'type': 'photo', 't0': a0, 't1': a1, 'x': 140, 'y': 150, 'w': 800, 'h': 700, 'src': CM + '502_Layers_of_epidermis.jpg', 'fit': 'contain', 'bg': '#ffffff',
       'label': 'Autoimmune: your immune system attacks your own skin', 'credit': 'OpenStax College, CC BY 3.0'})
K(T('ye', T('attack')) - 0.03, T('aur', T('galti')) - 0.05, ['IT\'S *NOT* YOUR FAULT'], x=540, y=330, sizes=[110], anim='slam')
K(T('aur', T('galti')) - 0.03, T('aur', T('genes')) - 0.05, ['STOP BLAMING YOURSELF.', 'STOP BLAMING YOUR *GENES*.'], x=540, y=300, sizes=[76, 76], anim='rise', stagger=2.0)
h0 = T('aur', T('genes')) - 0.08; h1 = (T('pehla') - 0.4) - 0.08
S.card(h0, h1)
S.add({'type': 'chain', 't0': h0, 't1': h1, 'y': 150, 'title': 'Hiding it makes it worse', 'show': 4, 'items': [
    {'t': T('chhupa', h0), 'text': 'You *hide* it'}, {'t': T('sharam', h0), 'text': 'More *shame*', 'st': 'up', 'stc': 'red'},
    {'t': T('stress', h0), 'text': 'More *stress*', 'st': 'up', 'stc': 'red'}, {'t': T('flare', h0), 'text': 'More *flare-ups*', 'st': 'up', 'stc': 'red'},
    {'t': T('badhta', h0), 'text': 'Psoriasis gets *worse*', 'st': 'up', 'stc': 'red'}]})
K((T('pehla') - 0.4) - 0.03, T('agar', T('karna')) - 0.05, ['STEP 1: *UNDERSTAND IT*', 'STEP 2: *NO SHAME*'], x=540, y=300, sizes=[80, 80], anim='slam', stagger=2.2)
K(T('agar', T('karna')) - 0.03, T('naam') - 0.05, ['PSORIASIS AT HOME?', 'COMMENT A *HEART*'], x=540, y=300, sizes=[84, 110], anim='slam', stagger=2.4)
K(T('naam') - 0.03, T('mera') - 0.05, ['NO NAME NEEDED.', '*YOU\'RE NOT ALONE.*'], x=540, y=300, sizes=[84, 96], anim='rise', stagger=2.2)
cta = T('mera') - 0.05
S.add({'type': 'cta', 't0': cta, 't1': D + 2, 'y': 980, 'kicker': 'Comment a heart', 'title': 'You are<br>*not alone*', 'sub': 'My job was to bring you the science. The decision is yours.', 'button': 'FOLLOW', 'hideCaps': True})
S.punch(cta, 0.06, 99)
S.alt_zoom([1.0, 1.22, 1.08, 1.32]); S.cam['faceY'] = 0.40; S.cam['grain'] = 4
S.cam['card'] = {'rect': [80, 1010, 920, 800], 'r': 44, 'scale': 1.1, 'faceY': 0.5}
caps = S.captions(hl_pats=[r'dm', r'dms', r'psoriasis', r'chhupa', r'chhupaate', r'sharam', r'saikdon', r'gandagi', r'77%', r'duniya', r'doston', r'family',
                           r'bachchon', r'science', r'study', r'depression', r'patches', r'stigma', r'predictor', r'reaction', r'taane', r'nazrein', r'define',
                           r'phail', r'phailta', r'khatarnaak', r'stress', r'cortisol', r'immune', r'flare', r'biological', r'trigger', r'mummy', r'papdi',
                           r'treatment', r'autoimmune', r'attack', r'galti', r'genes', r'dosh', r'step', r'heart', r'akele'])
S.save(caps, cta_t=cta, hold=1.0, brand={'text': 'Fit<b>Finfluencer</b>', 't0': 3.0, 't1': cta})
