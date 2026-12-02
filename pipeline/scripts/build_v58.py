import sys
from spec_lib2 import Spec
S = Spec(sys.argv[1], 'v58', mood='serious'); T, TE = S.T, S.TE
D = S.tl['dur']; G = '#37F59B'; R = '#FF4D5E'; Y = '#FFC53D'; K = S.kin; Bh = S.behind; B = S.broll
def big(t0, t1, num, line2, col=G, s2=[64, 80]):
    K(t0, t1, [num], x=540, y=230, sizes=[300], font='anton', anim='slam', color=col)
    K(t0 + 0.6, t1, line2, x=540, y=560, sizes=s2, anim='rise', stagger=0.8)
def card(t0, t1): S.card(t0 - 0.05, t1 - 0.05)
# ---------------- hook
K(0.05, 5.3, ['STRUGGLING WITH', '*PSORIASIS?*'], x=540, y=300, sizes=[90, 140], anim='slam', stagger=0.9)
K(5.35, 8.0, ['*5 STEPS*', 'TO CALM YOUR FLARES'], x=540, y=300, sizes=[150, 76], anim='slam', stagger=0.9)
K(8.05, 12.95, ['PRACTICAL. SCIENCE-BASED.', '*AT HOME.*'], x=540, y=300, sizes=[70, 130], anim='rise', stagger=2.0)
# ---------------- step 1: food
K(13.0, 19.25, ['STEP 1', '*CHANGE YOUR FOOD*'], x=540, y=300, sizes=[90, 110], anim='slam', stagger=0.9)
K(16.1, 19.25, ['THE MOST IMPORTANT TRIGGER'], x=540, y=1180, sizes=[54], font='oswald', anim='rise', fit=1000)
card(19.3, 31.15)
S.add({'type': 'checklist', 't0': 19.25, 't1': 31.1, 'y': 150, 'title': 'Stop these', 'cls': 'dense', 'items': [
    {'t': 20.4, 'text': 'Refined *sugar*', 'mark': 'x'}, {'t': 22.0, 'text': 'Refined oil, *fried food*', 'mark': 'x'},
    {'t': 25.1, 'text': '*Maida*', 'mark': 'x'}, {'t': 26.3, 'text': '*Packaged* snacks', 'mark': 'x'},
    {'t': 29.1, 'text': '*Alcohol*, *smoking*', 'mark': 'x'}]})
K(31.15, 33.55, ['STOP', '*ALL OF IT*'], x=540, y=300, sizes=[110, 140], anim='slam', stagger=0.5)
K(33.6, 38.95, ['PSORIASIS IS SIGNALLING:', '"IGNORE THIS AND I\'LL *GROW*"'], x=540, y=300, sizes=[66, 76], anim='rise', stagger=1.6)
card(39.0, 60.45)
S.add({'type': 'checklist', 't0': 38.95, 't1': 60.4, 'y': 150, 'title': 'Start these', 'cls': 'dense', 'items': [
    {'t': 40.5, 'text': '*Haldi doodh* daily', 'mark': 'check'}, {'t': 42.8, 'text': '*Walnuts*, *flaxseed*', 'mark': 'check'},
    {'t': 47.7, 'text': '*Omega-3* from somewhere', 'mark': 'check'}, {'t': 50.0, 'text': '*Greens*: palak, lauki, karela', 'mark': 'check'},
    {'t': 57.0, 'text': '*Dahi* for your gut', 'mark': 'check'}]})
big(60.45, 65.65, '52%', ['GOT RELIEF JUST BY', '*CHANGING THEIR FOOD*'], s2=[64, 76])
K(65.7, 68.05, ['NO EXTRA', '*MEDICINE*'], x=540, y=300, sizes=[110, 140], anim='slam', stagger=0.5)
# ---------------- step 2: stress
K(68.1, 72.55, ['STEP 2', '*STRESS MANAGEMENT*'], x=540, y=300, sizes=[90, 104], anim='slam', stagger=0.9)
K(72.6, 73.95, ['*NOT OPTIONAL*'], x=540, y=330, sizes=[130], anim='slam')
f0 = 73.95; f1 = 83.15
card(f0, f1)
fn = [{'t': 74.0, 'x': 500, 'y': 60, 'text': 'Stress *controlled*'}, {'t': 75.2, 'x': 500, 'y': 210, 'text': '*Cortisol* controlled'},
      {'t': 77.3, 'x': 500, 'y': 360, 'text': '*Immune system* calms'}, {'t': 79.6, 'x': 500, 'y': 520, 'text': 'FLARES CONTROLLED', 'target': True}]
fw = [{'t': 74.9, 'd': 'M 500 102 L 500 168'}, {'t': 76.9, 'd': 'M 500 252 L 500 318'}, {'t': 79.2, 'd': 'M 500 402 L 500 472'}]
S.add({'type': 'flow', 't0': f0, 't1': f1, 'y': 140, 'w': 1000, 'h': 620, 'nodes': fn, 'wires': fw})
B(4800, 83.15, 86.25, off=1.0)
B(40656, 86.25, 90.25, off=1.0)
S.add({'type': 'chips', 't0': 83.15, 't1': 96.95, 'y': 220, 'items': [
    {'t': 84.0, 'text': '10 min *pranayam*'}, {'t': 86.3, 'text': '10-15 min *walk*'}, {'t': 90.3, 'text': 'Anything that keeps you *calm*'},
    {'t': 93.6, 'text': 'A *meditative mind*'}]})
K(97.0, 99.55, ['LOVE PAINTING?', '*PAINT.*'], x=540, y=300, sizes=[100, 150], anim='slam', stagger=1.4)
K(99.6, 103.55, ['GET LOST IN IT.', 'THAT\'S *MEDITATION*'], x=540, y=300, sizes=[90, 104], anim='rise', stagger=2.0)
B(4856, 103.6, 105.4, off=2.0)
K(103.6, 105.35, ['LOVE DANCING?', '*DANCE.*'], x=540, y=300, sizes=[100, 150], anim='slam', stagger=0.9)
K(105.4, 108.35, ['MEDITATE', 'YOUR *MIND*'], x=540, y=300, sizes=[110, 130], anim='rise', stagger=0.7)
K(108.4, 114.25, ['MEDITATION ISN\'T ONLY', '*SITTING & BREATHING*'], x=540, y=300, sizes=[76, 90], anim='rise', stagger=1.8)
K(114.3, 117.65, ['THAT\'S A VERY', '*WRONG EXAMPLE*'], x=540, y=300, sizes=[90, 110], anim='slam', stagger=1.2)
# ---------------- step 3: gut
K(117.7, 121.05, ['STEP 3', '*FIX YOUR GUT*'], x=540, y=300, sizes=[90, 130], anim='slam', stagger=0.9)
K(121.1, 123.85, ['NO GOOD FOOD =', '*NO GUT HEALTH*'], x=540, y=300, sizes=[90, 104], anim='rise', stagger=1.4)
big(123.9, 127.55, '70%', ['OF YOUR IMMUNE SYSTEM', 'IS IN YOUR *GUT*'], s2=[64, 80])
K(127.6, 134.65, ['GUT DOWN = IMMUNITY DOWN', '= *SKIN DOWN*'], x=540, y=300, sizes=[70, 110], anim='slam', stagger=2.0)
card(134.7, 148.05)
S.add({'type': 'checklist', 't0': 134.65, 't1': 148.0, 'y': 150, 'title': 'Feed your gut', 'cls': 'dense', 'items': [
    {'t': 134.7, 'text': '*Dahi*, fermented food', 'mark': 'check'}, {'t': 136.6, 'text': '*Idli, dosa, kanji, achaar*', 'mark': 'check'},
    {'t': 138.6, 'text': 'More *fiber*', 'mark': 'check'}, {'t': 140.8, 'text': '*Isabgol* (psyllium husk)', 'mark': 'check'},
    {'t': 143.8, 'text': 'Sabzi, *chhilke waali daal*', 'mark': 'check'}]})
K(148.1, 153.05, ['STOP MAIDA & PACKETS', 'THEY HARM YOUR *GUT MICROBIOME*'], x=540, y=300, sizes=[80, 66], anim='slam', stagger=1.8)
# ---------------- step 4: moisturise + sun + vitamin D
B(50426, 153.1, 156.0, off=2.0)
K(153.1, 155.95, ['STEP 4', '*MOISTURIZE DAILY*'], x=540, y=300, sizes=[90, 104], anim='slam', stagger=0.6)
K(156.0, 161.35, ['DRY SKIN =', 'AN *INVITATION* TO FLARES'], x=540, y=300, sizes=[100, 84], anim='rise', stagger=2.2)
K(161.4, 165.75, ['DRY SKIN CRACKS:', 'EASIER *KOEBNER EFFECT*'], x=540, y=300, sizes=[90, 84], anim='slam', stagger=1.4)
B(4397, 165.8, 168.3, off=1.0)
K(165.8, 168.25, ['SUNLIGHT', '*MATTERS*'], x=540, y=300, sizes=[120, 140], anim='slam', stagger=0.9)
S.add({'type': 'chips', 't0': 168.25, 't1': 183.65, 'y': 220, 'items': [
    {'t': 168.3, 'text': 'But *controlled*'}, {'t': 169.2, 'text': 'UV *slows* skin cell growth'}, {'t': 173.2, 'text': '*15-20 min* daily'},
    {'t': 176.4, 'text': '*Never burn*: Koebner effect'}]})
K(183.7, 185.75, ['VITAMIN *D*'], x=540, y=330, sizes=[150], anim='slam')
K(185.8, 189.85, ['DEFICIENT?', '*TAKE A SUPPLEMENT*'], x=540, y=300, sizes=[110, 104], anim='rise', stagger=1.2)
K(189.9, 193.15, ['LOW VITAMIN D', 'IS LINKED TO *PSORIASIS*'], x=540, y=300, sizes=[100, 84], anim='slam', stagger=0.9)
# ---------------- step 5: doctor
B(4779, 193.2, 196.1, off=1.0)
K(193.2, 196.05, ['STEP 5', '*SEE A DOCTOR*'], x=540, y=300, sizes=[90, 130], anim='slam', stagger=0.6)
K(196.1, 201.15, ['IS IT REALLY', '*PSORIASIS?*'], x=540, y=300, sizes=[100, 140], anim='rise', stagger=1.6)
K(201.2, 205.85, ['AN *AUTOIMMUNE*', 'DISEASE'], x=540, y=300, sizes=[120, 110], anim='slam', stagger=0.6)
K(205.9, 210.85, ['MANAGE IT AT HOME,', 'BUT SEE A *DERMATOLOGIST*'], x=540, y=300, sizes=[84, 84], anim='rise', stagger=1.4)
K(210.9, 214.25, ['STEROID', '*CREAMS*'], x=540, y=300, sizes=[120, 140], anim='slam', stagger=0.8)
K(214.3, 220.25, ['MY VIEW: I DON\'T', '*SUPPORT* THEM'], x=540, y=300, sizes=[90, 110], anim='rise', stagger=1.2)
K(220.3, 225.05, ['MY MOTHER USED THEM', 'FOR A *LONG TIME*'], x=540, y=300, sizes=[84, 104], anim='rise', stagger=1.0)
K(225.1, 227.55, ['FLARES CAME BACK', '*JUST AS FAST*'], x=540, y=300, sizes=[90, 110], anim='slam', stagger=0.8)
# ---------------- mother's result
K(227.6, 231.35, ['STEP BY STEP:', 'MOM IS *BETTER* TODAY'], x=540, y=300, sizes=[90, 96], anim='slam', stagger=1.8)
big(231.4, 234.15, '80%+', ['OF HER PSORIASIS', '*UNDER CONTROL*'], s2=[64, 80])
K(234.2, 236.05, ['NOT A ~CURE~.', '*CONTROL.*'], x=540, y=300, sizes=[110, 150], anim='slam', stagger=0.9)
K(236.1, 242.45, ['AFTER YEARS OF SUFFERING,', 'CONTROL IS *HUGE*'], x=540, y=300, sizes=[70, 120], anim='rise', stagger=3.0)
# ---------------- share
K(242.5, 245.65, ['SAVE IT.', 'SEND IT TO *FAMILY & FRIENDS*'], x=540, y=300, sizes=[120, 70], anim='slam', stagger=0.7)
K(245.7, 250.6, ['GET IT TO', '*WHOEVER NEEDS IT*'], x=540, y=300, sizes=[100, 110], anim='rise', stagger=1.6)
cta = 250.65
S.add({'type': 'cta', 't0': cta, 't1': D + 2, 'y': 980, 'kicker': 'Psoriasis: the 5-step plan', 'title': '5 steps to<br>*calm your flares*', 'sub': 'My job was to bring you the science. The decision is yours.', 'button': 'FOLLOW', 'hideCaps': True})
S.punch(cta, 0.06, 99)
S.alt_zoom([1.0, 1.22, 1.08, 1.32]); S.cam['faceY'] = 0.40; S.cam['grain'] = 4
S.cam['card'] = {'rect': [80, 1010, 920, 800], 'r': 44, 'scale': 1.1, 'faceY': 0.5}
caps = S.captions(hl_pats=[r'psoriasis', r'paanch', r'steps?', r'practical', r'science.?based', r'flare', r'khaana', r'trigger', r'sugar', r'refined', r'oil',
                           r'tala', r'maida', r'packaged', r'snacks', r'alcohol', r'smoking', r'signal', r'haldi', r'doodh', r'akhrot', r'alsi', r'omega.?3',
                           r'green', r'paalak', r'lauki', r'karela', r'antioxidants', r'dahi', r'gut', r'immune', r'52%', r'relief', r'dawaai', r'stress',
                           r'management', r'optional', r'cortisol', r'control', r'pranayam', r'walk', r'shaant', r'meditative', r'painting', r'meditate',
                           r'dance', r'meditation', r'galat', r'70%', r'fermented', r'idli', r'dosa', r'kanji', r'achaar', r'fiber', r'isabgol', r'psyllium',
                           r'microbiome', r'moisturizer', r'dry', r'invitation', r'koebner', r'dhoop', r'controlled', r'sunlight', r'uv', r'slow', r'15', r'20',
                           r'sunburn', r'vitamin', r'supplement', r'deficiency', r'doctor', r'autoimmune', r'dermatologist', r'steroids?', r'cream', r'mummy',
                           r'better', r'80%', r'cure', r'save', r'zimmedaari', r'science'])
S.save(caps, cta_t=cta, hold=1.0, brand={'text': 'Fit<b>Finfluencer</b>', 't0': 3.0, 't1': cta})
