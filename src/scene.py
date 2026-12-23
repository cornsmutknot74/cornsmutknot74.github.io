# The valley: ink mountains in mist (China), cypresses and a farmhouse (Tuscany), and one small pavilion looking across at them.
MID=[((0,296),(190,286),(350,402),(570,424)),((570,424),(720,438),(890,438),(1040,418)),((1040,418),(1240,390),(1420,286),(1600,300))]
def y_at(x):
    for a,b,c,d in MID:
        if a[0]<=x<=d[0]:
            lo,hi=0,1
            f=lambda t,k:(1-t)**3*a[k]+3*(1-t)**2*t*b[k]+3*(1-t)*t*t*c[k]+t**3*d[k]
            for _ in range(40):
                m=(lo+hi)/2
                if f(m,0)<x: lo=m
                else: hi=m
            return f(lo,1)
def cypress(x,h):
    y=y_at(x)+3; w=h*.13
    return f'M{x} {y:.1f}C{x-w:.1f} {y-h*.12:.1f} {x-w:.1f} {y-h*.62:.1f} {x} {y-h:.1f}C{x+w:.1f} {y-h*.62:.1f} {x+w:.1f} {y-h*.12:.1f} {x} {y:.1f}Z'
def house(x):
    y=y_at(x)+2
    return f'M{x-17} {y:.1f}V{y-17:.1f}L{x-20} {y-17:.1f}L{x} {y-27:.1f}L{x+20} {y-17:.1f}H{x+17}V{y:.1f}Z'
def pavilion(x):
    y=y_at(x)+3; p=lambda *q:' '.join(f'{a:.1f}' for a in q)
    return (f'M{x-15} {y:.1f}V{y-22:.1f}h2.6V{y:.1f}ZM{x+12.4} {y:.1f}V{y-22:.1f}h2.6V{y:.1f}ZM{x-19} {y:.1f}v-3h38v3Z'
            f'M{p(x-25,y-24)}C{p(x-14,y-23,x-7,y-29,x-3,y-37)}L{p(x,y-42)}L{p(x+3,y-37)}C{p(x+7,y-29,x+14,y-23,x+25,y-24)}C{p(x+16,y-20,x-16,y-20,x-25,y-24)}Z')
def scene(goat):
    mid='M0 296C190 286 350 402 570 424 720 438 890 438 1040 418 1240 390 1420 286 1600 300'
    trees=''.join(cypress(x,h) for x,h in((96,64),(122,78),(150,70),(300,52),(322,66),(346,58),(612,50),(632,66),(654,56),(1392,50),(1414,62)))
    return f'''<svg id="valley" viewBox="0 0 1600 520" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--m1)"/><stop offset=".75" stop-color="var(--m1)" stop-opacity="0"/></linearGradient><linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--m2)"/><stop offset=".95" stop-color="var(--m2)" stop-opacity="0"/></linearGradient></defs>
<path data-s=".22" fill="url(#g1)" d="M0 190C40 180 62 84 112 74 158 66 176 160 214 168 256 176 262 44 322 30 382 18 404 142 446 186 500 238 560 236 610 206 648 184 668 150 700 150 740 150 756 214 812 240 880 268 930 240 966 192 1000 148 1012 62 1074 48 1136 36 1150 128 1192 164 1226 190 1246 110 1296 100 1350 92 1368 178 1412 190 1460 200 1480 118 1530 110 1564 106 1584 140 1600 150V430H0Z"/>
<path data-s=".14" fill="url(#g2)" d="M0 262C70 250 110 172 176 168 244 166 270 248 340 268 420 290 450 232 512 232 586 232 640 318 760 330 900 340 960 262 1036 246 1100 232 1130 270 1186 262 1262 250 1290 178 1362 176 1440 176 1480 250 1600 244V480H0Z"/>
<circle data-s=".3" cx="800" cy="352" r="50" fill="var(--sun)"/>
<g fill="var(--m3)"><path id="ridge" d="{mid}" fill="none"/><path d="{mid}V520H0Z"/><path d="{trees}{house(224)}{house(698)}{pavilion(960)}{pavilion(1290)}"/></g>
<path fill="var(--sun)" d="M{694} {y_at(698)-13:.1f}h6v7h-6ZM{220} {y_at(224)-13:.1f}h6v7h-6Z"/>
<g id="goat" style="display:none">{goat}<g id="meh" style="display:none"><rect x="-34" y="-58" width="152" height="36" rx="18" fill="#f3ecdd"/><text x="42" y="-33" text-anchor="middle" fill="#1a1206" font-family="Alegreya Sans,sans-serif" font-weight="700" font-size="20">Meh-eh-eh-eh</text></g></g>
<path fill="var(--land)" d="M0 432C260 444 500 494 800 494 1100 494 1350 440 1600 426V521H0Z"/>
</svg>'''
GOAT='<g stroke="#cfc6b4" stroke-width="5" stroke-linecap="round"><path class="lg b" d="M25 44V65"/><path class="lg a" d="M52 44V65"/></g><g stroke="#f3ecdd" stroke-width="5" stroke-linecap="round"><path class="lg a" d="M31 44V66"/><path class="lg b" d="M58 44V66"/></g><path d="M17 31L9 22" stroke="#f3ecdd" stroke-width="6" stroke-linecap="round"/><path fill="#f3ecdd" d="M16 38C14 27 24 25 34 26 44 27 50 25 55 17L60 9 73 14C74 22 68 28 65 36 63 46 57 49 48 49 40 52 32 52 26 49 19 49 17 45 16 38Z"/><path fill="#f3ecdd" d="M57 8C61 3 68 4 72 8L82 17C84 20 81 23 77 22L63 20Z"/><path fill="none" stroke="#8d8069" stroke-width="4" stroke-linecap="round" d="M64 6C61-3 54-6 47-4"/><path fill="#cfc6b4" d="M60 9L49 11C51 16 57 16 62 13ZM72 22L77 23 74 33Z"/><circle cx="70" cy="11" r="1.8" fill="#1a1206"/>'
