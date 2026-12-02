# Portrait (reel) diagrams for the 'anim' overlay component; reuses lf_svg primitives.
from lf_svg import svg, txt, BRAIN, SULCI, GOLD, RED, GREEN, WHITE, MUTED, FONT, HEAD

def title(w, s, t): return txt(w / 2, 56, s.upper(), t, 50, GOLD, style=HEAD)

# lateral (side) view of the brain, front = left: cerebrum, Sylvian fissure, central sulcus, gyri, cerebellum, brainstem
LAT = ('M 170 330 C 140 230 200 120 320 95 C 420 70 540 75 630 110 C 720 145 780 220 775 300 C 772 360 740 405 690 420 '
       'C 640 430 600 420 560 430 C 520 470 450 490 380 480 C 320 472 280 450 260 420 C 250 405 245 395 235 390 C 200 385 175 365 170 330 Z')
CEREB = 'M 565 438 C 595 478 665 505 722 486 C 765 470 775 432 742 418 C 700 428 640 436 565 438 Z'
STEM = 'M 515 462 C 522 500 528 530 534 560 L 574 560 C 568 528 566 498 572 452'
LINES = ['M 258 398 C 320 362 420 342 525 332', 'M 470 88 C 452 170 470 250 440 330',
         'M 230 250 C 260 230 280 260 310 240 C 340 220 360 250 390 230', 'M 210 320 C 250 300 270 330 310 310',
         'M 340 140 C 360 180 330 210 360 250', 'M 560 120 C 540 170 575 210 550 260', 'M 640 170 C 610 220 650 260 620 310',
         'M 700 240 C 670 280 710 320 680 360', 'M 330 430 C 380 410 440 420 500 400']
FOLIA = ['M 590 448 C 640 466 700 470 748 446', 'M 605 465 C 650 480 700 482 738 464', 'M 628 482 C 665 492 700 492 726 480']
def brain_svg(t, stroke, fill, a='draw', d=1.0):
    b = f'<path d="{LAT}" fill="{fill}" stroke="{stroke}" stroke-width="5" data-t="{t:.2f}" data-a="{a}" data-d="{d}"/>'
    b += f'<path d="{CEREB}" fill="{fill}" stroke="{stroke}" stroke-width="4" data-t="{t+0.2:.2f}" data-a="{a}" data-d="{d}"/>'
    b += f'<path d="{STEM}" fill="none" stroke="{stroke}" stroke-width="4" data-t="{t+0.2:.2f}" data-a="{a}" data-d="{d}"/>'
    return b
def brain_age(t, t_count, age0, age1, label='BRAIN AGE', sub='', w=900, unit=' YRS'):
    """Side-view brain that 'ages': the counter runs age0 -> age1 and the outline shifts from green to red."""
    b = title(w, label, t) + '<g transform="translate(0,40)">'
    b += brain_svg(t, GREEN, 'rgba(55,245,155,.08)')
    b += brain_svg(t_count, RED, 'rgba(255,77,94,.14)', a='fade', d=1.2)
    for i, s in enumerate(LINES + FOLIA): b += f'<path d="{s}" fill="none" stroke="rgba(255,255,255,.32)" stroke-width="3" stroke-linecap="round" data-t="{t+0.3+i*0.05:.2f}" data-a="draw" data-d="0.7"/>'
    b += '</g>'
    b += f'<text x="{w/2}" y="770" text-anchor="middle" font-size="160" fill="{GOLD}" style="{HEAD}" data-t="{t_count:.2f}" data-a="count" data-from="{age0}" data-to="{age1}" data-u="{unit}" data-d="1.4">{age0}{unit}</text>'
    if sub: b += txt(w / 2, 840, sub, t_count + 1.0, 36, MUTED, style=FONT, weight=500)
    return svg(w, 870, b)

def study_card(t, journal, n_text, finding, t_find, w=900):
    """A 'published study' card: journal name, sample size, the finding."""
    b = f'<rect x="20" y="10" width="{w-40}" height="560" rx="36" fill="rgba(11,13,18,.88)" stroke="rgba(255,255,255,.16)" stroke-width="3" data-t="{t:.2f}" data-a="fade"/>'
    b += txt(70, 90, 'PUBLISHED STUDY', t + 0.1, 30, GOLD, anchor='start')
    b += txt(70, 175, journal, t + 0.25, 58, WHITE, anchor='start')
    b += f'<line x1="70" y1="220" x2="{w-70}" y2="220" stroke="rgba(255,255,255,.15)" stroke-width="3" data-t="{t+0.3:.2f}" data-a="draw"/>'
    b += txt(70, 330, n_text, t + 0.5, 92, GOLD, anchor='start', a='pop')
    b += txt(70, 450, finding[0], t_find, 46, WHITE, anchor='start', style=FONT, weight=700)
    if len(finding) > 1: b += txt(70, 515, finding[1], t_find + 0.25, 46, RED, anchor='start', style=FONT, weight=700)
    return svg(w, 590, b)

def ranking(t, rows, w=900, head='WHAT CUTS LIFE EXPECTANCY MOST'):
    """Ranked bars; rows = [(label, frac, t_row, colour)]."""
    b = title(w, head, t)
    for i, (lab, fr, tr, col) in enumerate(rows):
        y = 150 + i * 150
        b += txt(40, y, f'{i+1}. {lab}', tr, 56, WHITE, anchor='start', style=FONT, weight=700)
        b += f'<rect x="40" y="{y+22}" width="{(w-80)*fr:.0f}" height="34" rx="17" fill="{col}" data-t="{tr+0.15:.2f}" data-a="grow" data-d="0.7"/>'
    return svg(w, 150 + len(rows) * 150, b)

# typical adult hypnogram: (start hour, level) with levels 0 W, 1 REM, 2 N1, 3 N2, 4 N3; deep sleep early, REM grows later
HYP = [(0, 0), (0.1, 2), (0.2, 3), (0.4, 4), (1.1, 3), (1.3, 1), (1.5, 3), (1.7, 4), (2.4, 3), (2.8, 1), (3.1, 3), (3.4, 4), (3.7, 3),
       (4.2, 1), (4.7, 3), (5.5, 1), (6.2, 3), (6.8, 1), (7.6, 2), (7.8, 0), (8.0, 0)]
LEV = ['AWAKE', 'REM', 'N1', 'N2', 'N3']
def hypnogram(t, w=900, head='ONE NIGHT OF SLEEP', t_n3=None, t_rem=None, t_late=None, t_early=None, t_halves=None):
    """Step chart of the sleep stages through the night. Optional reveals: N3 blocks (gold), REM blocks (red),
    halves divider, 'sleep late' (first half greyed) and 'wake early' (second half greyed)."""
    X0, X1, Y0, DY = 150, w - 30, 120, 95
    X = lambda h: X0 + (X1 - X0) * h / 8; Y = lambda l: Y0 + l * DY
    b = title(w, head, t)
    for l, n in enumerate(LEV):
        b += txt(X0 - 20, Y(l) + 13, n, t + 0.1, 38, RED if n == 'REM' else (GOLD if n == 'N3' else MUTED), anchor='end')
        b += f'<line x1="{X0}" y1="{Y(l)}" x2="{X1}" y2="{Y(l)}" stroke="rgba(255,255,255,.08)" stroke-width="2" data-t="{t+0.1:.2f}" data-a="fade"/>'
    d = ''
    for (h, l), (h2, _) in zip(HYP, HYP[1:]): d += (f'M {X(h):.0f} {Y(l)} ' if not d else f'L {X(h):.0f} {Y(l)} ') + f'L {X(h2):.0f} {Y(l)} '
    b += f'<path d="{d}" fill="none" stroke="{WHITE}" stroke-width="6" stroke-linejoin="round" data-t="{t+0.3:.2f}" data-a="draw" data-d="2.2"/>'
    for (h, l), (h2, _) in zip(HYP, HYP[1:]):
        if l == 4 and t_n3: b += f'<rect x="{X(h):.0f}" y="{Y(4)-14}" width="{X(h2)-X(h):.0f}" height="28" rx="8" fill="{GOLD}" data-t="{t_n3:.2f}" data-a="grow" data-d="0.5"/>'
        if l == 1 and t_rem: b += f'<rect x="{X(h):.0f}" y="{Y(1)-14}" width="{X(h2)-X(h):.0f}" height="28" rx="8" fill="{RED}" data-t="{t_rem:.2f}" data-a="grow" data-d="0.5"/>'
    yb = Y(4) + 60
    for hh in range(0, 9, 2): b += txt(X(hh), yb, f'{hh}h', t + 0.2, 32, MUTED, style=FONT, weight=500)
    if t_halves:
        b += f'<line x1="{X(4)}" y1="{Y0-30}" x2="{X(4)}" y2="{Y(4)+25}" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 8" data-t="{t_halves:.2f}" data-a="fade"/>'
        b += txt(X(2), yb + 55, '1ST HALF: DEEP SLEEP', t_halves, 34, GOLD) + txt(X(6), yb + 55, '2ND HALF: REM', t_halves + 0.3, 34, RED)
    if t_late: b += f'<rect x="{X0}" y="{Y0-30}" width="{X(4)-X0:.0f}" height="{Y(4)-Y0+60}" fill="rgba(8,9,12,.78)" data-t="{t_late:.2f}" data-a="fade"/>' + txt(X(2), Y(2), 'SLEPT LATE', t_late + 0.2, 44, WHITE)
    if t_early: b += f'<rect x="{X(4)}" y="{Y0-30}" width="{X1-X(4):.0f}" height="{Y(4)-Y0+60}" fill="rgba(8,9,12,.78)" data-t="{t_early:.2f}" data-a="fade"/>' + txt(X(6), Y(2), 'WOKE EARLY', t_early + 0.2, 44, WHITE)
    return svg(w, yb + 80, b)
