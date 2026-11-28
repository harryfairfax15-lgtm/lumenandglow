# Builds the realistic room demo: returns (defs_svg, before_svg, after_svg)
def planks():
    s=''
    for i in range(1,14):
        x0=70+i*260/14; xf=(x0-200)*(400/260)+200
        s+=f'<line x1="{x0:.1f}" y1="200" x2="{xf:.1f}" y2="300"/>'
    for y in (214,232,256,286):
        s+=f'<line x1="0" y1="{y}" x2="400" y2="{y}" opacity=".35"/>'
    return s
DEFS=f'''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="gBack" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EFE7DB"/><stop offset="1" stop-color="#E2D7C6"/></linearGradient>
<linearGradient id="gLeft" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#CFC2AE"/><stop offset="1" stop-color="#DDD1BF"/></linearGradient>
<linearGradient id="gRight" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#C9BBA6"/><stop offset="1" stop-color="#D9CCB9"/></linearGradient>
<linearGradient id="gCeil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9E4DB"/><stop offset="1" stop-color="#F2EEE7"/></linearGradient>
<linearGradient id="gFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9C7550"/><stop offset="1" stop-color="#6E4D31"/></linearGradient>
<linearGradient id="gSofa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A968F"/><stop offset="1" stop-color="#6C7872"/></linearGradient>
<linearGradient id="gRug" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E6DCCB"/><stop offset="1" stop-color="#D5C8B3"/></linearGradient>
<linearGradient id="skyDay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FD0F2"/><stop offset="1" stop-color="#E8F4FB"/></linearGradient>
<linearGradient id="skyEve" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3F4C82"/><stop offset=".55" stop-color="#C77A74"/><stop offset="1" stop-color="#F3B26E"/></linearGradient>
<linearGradient id="skyNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070B1C"/><stop offset="1" stop-color="#1B2547"/></linearGradient>
<linearGradient id="sunPatch" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF7E2" stop-opacity=".85"/><stop offset="1" stop-color="#FFF7E2" stop-opacity="0"/></linearGradient>
<linearGradient id="sunPatchE" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFB873" stop-opacity=".6"/><stop offset="1" stop-color="#FFB873" stop-opacity="0"/></linearGradient>
<radialGradient id="warmPool" cx="50%" cy="0%" r="100%"><stop offset="0" stop-color="#FFC56E" stop-opacity=".95"/><stop offset=".55" stop-color="#FFB050" stop-opacity=".35"/><stop offset="1" stop-color="#FFB050" stop-opacity="0"/></radialGradient>
<radialGradient id="warmGlow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFD48A" stop-opacity="1"/><stop offset=".4" stop-color="#FFB45A" stop-opacity=".45"/><stop offset="1" stop-color="#FFB45A" stop-opacity="0"/></radialGradient>
<radialGradient id="coolGlow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFF8EC" stop-opacity="1"/><stop offset=".45" stop-color="#FFF1DA" stop-opacity=".4"/><stop offset="1" stop-color="#FFF1DA" stop-opacity="0"/></radialGradient>
<radialGradient id="coolPool" cx="50%" cy="0%" r="100%"><stop offset="0" stop-color="#FFF6E6" stop-opacity=".9"/><stop offset="1" stop-color="#FFF6E6" stop-opacity="0"/></radialGradient>
<radialGradient id="shadow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#000" stop-opacity=".35"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<filter id="blur2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2"/></filter>
<filter id="blur6" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="6"/></filter>
<g id="base">
  <polygon points="0,0 400,0 330,40 70,40" fill="url(#gCeil)"/>
  <rect x="70" y="40" width="260" height="160" fill="url(#gBack)"/>
  <polygon points="0,0 70,40 70,200 0,300" fill="url(#gLeft)"/>
  <polygon points="400,0 330,40 330,200 400,300" fill="url(#gRight)"/>
  <polygon points="70,200 330,200 400,300 0,300" fill="url(#gFloor)"/>
  <g stroke="#5A3D25" stroke-width=".6" opacity=".35">{planks()}</g>
  <rect x="70" y="194" width="260" height="6" fill="#F4EFE7"/>
  <polygon points="0,292 70,196 70,200 0,300" fill="#EDE6DB"/><polygon points="400,292 330,196 330,200 400,300" fill="#E6DED1"/>
  <polygon points="0,0 70,40 330,40 400,0 400,2 331,42 69,42 0,2" fill="#F8F5F0" opacity=".7"/>
  <g transform="translate(214,66)"><rect width="72" height="50" fill="#F4EEE4" stroke="#5E4A3A" stroke-width="2.5"/><rect x="7" y="7" width="58" height="36" fill="#D9C7AC"/><path d="M7 43 L26 22 L38 33 L48 24 L65 43Z" fill="#B49879"/><circle cx="52" cy="16" r="4" fill="#E9D8B9"/></g>
  <ellipse cx="210" cy="199" rx="104" ry="7" fill="url(#shadow)"/>
  <rect x="122" y="140" width="176" height="34" rx="7" fill="url(#gSofa)"/>
  <rect x="112" y="166" width="196" height="24" rx="7" fill="#76827C"/>
  <rect x="104" y="150" width="22" height="42" rx="8" fill="#6A766F"/><rect x="294" y="150" width="22" height="42" rx="8" fill="#6A766F"/>
  <rect x="140" y="148" width="36" height="24" rx="6" fill="#D8B88E"/><rect x="246" y="148" width="36" height="24" rx="6" fill="#CDB295"/>
  <rect x="116" y="190" width="4" height="7" fill="#3A2C20"/><rect x="300" y="190" width="4" height="7" fill="#3A2C20"/>
  <polygon points="108,214 312,214 352,272 66,272" fill="url(#gRug)" opacity=".92"/>
  <ellipse cx="206" cy="252" rx="62" ry="8" fill="url(#shadow)"/>
  <polygon points="160,230 252,230 262,240 150,240" fill="#4A382A"/><polygon points="150,240 262,240 262,243 150,243" fill="#33261C"/>
  <rect x="156" y="243" width="4" height="13" fill="#33261C"/><rect x="252" y="243" width="4" height="13" fill="#33261C"/>
  <rect x="196" y="224" width="16" height="7" rx="2" fill="#E8E1D4"/><ellipse cx="230" cy="229" rx="8" ry="2.5" fill="#B9A890"/>
  <ellipse cx="88" cy="206" rx="16" ry="4" fill="url(#shadow)"/>
  <rect x="86" y="112" width="3" height="92" fill="#2E2A26"/><ellipse cx="87.5" cy="205" rx="10" ry="2.5" fill="#2E2A26"/>
  <path d="M74 114 h27 l-5 -17 h-17z" fill="#D9CBB4"/>
  <ellipse cx="352" cy="252" rx="22" ry="5" fill="url(#shadow)"/>
  <path d="M338 222 h28 l-4 30 h-20z" fill="#B9845A"/>
  <g fill="#557A4C"><ellipse cx="352" cy="200" rx="18" ry="24"/><ellipse cx="338" cy="186" rx="10" ry="16" transform="rotate(-25 338 186)"/><ellipse cx="366" cy="184" rx="10" ry="17" transform="rotate(22 366 184)"/></g>
  <g fill="#6B9160"><ellipse cx="350" cy="176" rx="7" ry="14"/><ellipse cx="358" cy="206" rx="8" ry="12"/></g>
  <line x1="205" y1="18" x2="205" y2="30" stroke="#BDB3A5" stroke-width="1"/><ellipse cx="205" cy="31" rx="6" ry="2.4" fill="#DCD5CA"/>
</g>
<g id="frame"><polygon points="12,66 56,82 56,170 12,190" fill="#F3EEE6" stroke="#F3EEE6" stroke-width="4" stroke-linejoin="round"/><polygon points="12,190 56,170 60,172 14,194" fill="#EFE8DD"/></g>
</defs></svg>'''

def time_layers():
    win='14,70 54,85 54,167 14,186'
    mull=lambda c:f'<line x1="34" y1="77" x2="34" y2="177" stroke="{c}" stroke-width="2.5"/>'
    return f'''
  <use href="#frame"/>
  <g class="t t-eve"><rect width="400" height="300" fill="#3B3456" opacity=".42" style="mix-blend-mode:multiply"/></g>
  <g class="t t-night"><rect width="400" height="300" fill="#0A0F22" opacity=".8" style="mix-blend-mode:multiply"/></g>
  <g class="t t-day"><polygon points="{win}" fill="url(#skyDay)"/><ellipse cx="30" cy="150" rx="18" ry="8" fill="#fff" opacity=".7"/>{mull("#F3EEE6")}</g>
  <g class="t t-eve"><polygon points="{win}" fill="url(#skyEve)"/>{mull("#A89A9C")}</g>
  <g class="t t-night"><polygon points="{win}" fill="url(#skyNight)"/><circle cx="44" cy="106" r="5" fill="#F3F1E6"/><g fill="#fff" opacity=".8"><circle cx="22" cy="92" r=".8"/><circle cx="26" cy="132" r=".7"/><circle cx="48" cy="142" r=".6"/></g>{mull("#3C4256")}</g>
  <g class="t t-day" style="mix-blend-mode:screen"><polygon points="56,206 118,206 178,292 72,300" fill="url(#sunPatch)" filter="url(#blur2)"/><polygon points="70,60 120,70 120,180 70,196" fill="#FFF8E8" opacity=".18"/></g>
  <g class="t t-eve" style="mix-blend-mode:screen"><polygon points="60,212 120,214 170,288 80,296" fill="url(#sunPatchE)" filter="url(#blur2)"/></g>'''

def moods():
    warm=f'''
  <g class="mood show" data-m="warm">
    <rect width="400" height="300" fill="#FF9B3D" opacity=".10" style="mix-blend-mode:screen"/><ellipse cx="205" cy="160" rx="240" ry="170" fill="url(#warmGlow)" opacity=".38" style="mix-blend-mode:screen"/>
    <g style="mix-blend-mode:screen">
      <polygon points="194,104 216,104 290,250 120,250" fill="url(#warmPool)" filter="url(#blur2)"/>
      <ellipse cx="205" cy="236" rx="70" ry="14" fill="#FFC064" opacity=".45" filter="url(#blur6)"/>
      <ellipse cx="88" cy="106" rx="34" ry="40" fill="url(#warmGlow)"/>
      <polygon points="76,114 100,114 128,200 50,200" fill="url(#warmPool)" opacity=".75" filter="url(#blur2)"/>
      <ellipse cx="104" cy="88" rx="22" ry="40" fill="url(#warmGlow)" opacity=".9"/>
      <ellipse cx="316" cy="88" rx="22" ry="40" fill="url(#warmGlow)" opacity=".9"/>
    </g>
    <line x1="205" y1="0" x2="205" y2="92" stroke="#2E2A26" stroke-width="1.2"/>
    <path d="M190 104 Q190 90 205 90 Q220 90 220 104Z" fill="#B88A3E"/><ellipse cx="205" cy="104" rx="15" ry="3" fill="#FFF1D0"/>
    <path d="M80 114 h17 l-3 -15 h-11z" fill="#FFE2AE" opacity=".9"/>
    <rect x="101" y="84" width="6" height="9" rx="1.5" fill="#C9A15B"/><rect x="313" y="84" width="6" height="9" rx="1.5" fill="#C9A15B"/>
  </g>'''
    dl=[(110,32),(205,32),(300,32),(70,10),(205,10),(340,10)]
    bright='<g class="mood" data-m="bright"><rect width="400" height="300" fill="#FFF6E8" opacity=".16" style="mix-blend-mode:screen"/><ellipse cx="205" cy="150" rx="250" ry="180" fill="url(#coolGlow)" opacity=".45" style="mix-blend-mode:screen"/><g style="mix-blend-mode:screen">'
    for x,y in dl:
        bright+=f'<polygon points="{x-6},{y+1} {x+6},{y+1} {x+(x-200)*.25+38},{y+190} {x+(x-200)*.25-38},{y+190}" fill="url(#coolPool)" opacity=".2" filter="url(#blur6)"/>'
        bright+=f'<ellipse cx="{x}" cy="{y+4}" rx="16" ry="9" fill="url(#coolGlow)"/>'
    bright+='<ellipse cx="205" cy="250" rx="160" ry="30" fill="#FFF5E4" opacity=".28" filter="url(#blur6)"/></g>'
    for x,y in dl: bright+=f'<ellipse cx="{x}" cy="{y}" rx="5.5" ry="1.8" fill="#FFFFFF"/>'
    bright+='</g>'
    statement='''
  <g class="mood" data-m="statement">
    <rect width="400" height="300" fill="#FF8C2E" opacity=".08" style="mix-blend-mode:screen"/>
    <g style="mix-blend-mode:screen">
      <ellipse cx="206" cy="150" rx="110" ry="96" fill="url(#warmGlow)" opacity=".75"/><ellipse cx="205" cy="160" rx="240" ry="170" fill="url(#warmGlow)" opacity=".3"/>
      <polygon points="180,128 232,128 300,250 112,250" fill="url(#warmPool)" filter="url(#blur2)"/>
      <rect x="70" y="190" width="260" height="6" fill="#FFC56E" filter="url(#blur2)"/>
      <ellipse cx="250" cy="60" rx="46" ry="12" fill="#FFD48A" opacity=".8" filter="url(#blur6)"/>
    </g>
    <g stroke="#2E2A26" stroke-width="1"><line x1="190" y1="0" x2="190" y2="96"/><line x1="206" y1="0" x2="206" y2="116"/><line x1="222" y1="0" x2="222" y2="90"/></g>
    <circle cx="190" cy="104" r="9" fill="#FFF3DA" stroke="#D9A14A" stroke-width=".8"/><circle cx="206" cy="125" r="11" fill="#FFF3DA" stroke="#D9A14A" stroke-width=".8"/><circle cx="222" cy="98" r="8" fill="#FFF3DA" stroke="#D9A14A" stroke-width=".8"/>
    <rect x="226" y="58" width="48" height="4" rx="2" fill="#C9A15B"/>
  </g>'''
    return '<g class="lights">'+warm+bright+statement+'</g>'

BEFORE=f'<svg viewBox="0 0 400 300" aria-hidden="true"><use href="#base"/>{time_layers()}</svg>'
AFTER=f'<svg class="after" viewBox="0 0 400 300" aria-hidden="true"><use href="#base"/>{time_layers()}{moods()}</svg>'

WIN='14,70 54,85 54,167 14,186'
BRASS='<linearGradient id="brassG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#A97A2E"/><stop offset=".45" stop-color="#F2CF86"/><stop offset=".62" stop-color="#E2B464"/><stop offset="1" stop-color="#9C6E26"/></linearGradient>'
DEFS=DEFS.replace('<g id="base">',BRASS+'<g id="base">',1)
CARD1=f'''<svg viewBox="0 0 400 300" aria-hidden="true"><use href="#base"/><use href="#frame"/><polygon points="{WIN}" fill="url(#skyDay)"/><line x1="34" y1="77" x2="34" y2="177" stroke="#F3EEE6" stroke-width="2.5"/>
<line x1="205" y1="31" x2="205" y2="80" stroke="#8C8378" stroke-width="1.2"/><rect x="201" y="78" width="8" height="6" fill="#CFC6B8"/><circle cx="205" cy="90" r="7" fill="#F6F2E6" stroke="#D8D0C2"/>
<rect x="12" y="12" width="96" height="24" rx="12" fill="rgba(0,0,0,.55)"/><text x="60" y="28" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" fill="#fff">Before</text></svg>'''
CARD2='''<svg viewBox="0 0 400 300" aria-hidden="true"><rect width="400" height="300" fill="#FFFFFF"/>
<rect width="400" height="34" fill="#F4EFE6"/><circle cx="18" cy="17" r="4" fill="#E0D6C6"/><circle cx="32" cy="17" r="4" fill="#E0D6C6"/><circle cx="46" cy="17" r="4" fill="#E0D6C6"/><rect x="64" y="9" width="270" height="16" rx="8" fill="#FFFFFF"/>
<ellipse cx="200" cy="268" rx="90" ry="8" fill="url(#shadow)"/>
<line x1="200" y1="34" x2="200" y2="118" stroke="#2E2A26" stroke-width="2"/><rect x="192" y="112" width="16" height="12" rx="2" fill="url(#brassG)"/>
<path d="M118 206 Q118 122 200 122 Q282 122 282 206 Z" fill="url(#brassG)"/><rect x="113" y="203" width="174" height="7" rx="3.5" fill="url(#brassG)"/>
<ellipse cx="200" cy="212" rx="70" ry="7" fill="#FFF3D6"/>
<rect x="150" y="238" width="100" height="22" rx="11" fill="#F6E3B4"/><text x="200" y="253" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" fill="#3A2E16">Brass dome pendant</text></svg>'''
CARD3=f'''<svg viewBox="0 0 400 300" aria-hidden="true" style="isolation:isolate"><use href="#base"/><use href="#frame"/>
<rect width="400" height="300" fill="#3B3456" opacity=".42" style="mix-blend-mode:multiply"/><polygon points="{WIN}" fill="url(#skyEve)"/><line x1="34" y1="77" x2="34" y2="177" stroke="#A89A9C" stroke-width="2.5"/>
<g style="mix-blend-mode:screen"><ellipse cx="205" cy="160" rx="240" ry="170" fill="url(#warmGlow)" opacity=".35"/><polygon points="186,108 224,108 300,250 110,250" fill="url(#warmPool)" filter="url(#blur2)"/><ellipse cx="205" cy="236" rx="74" ry="14" fill="#FFC064" opacity=".5" filter="url(#blur6)"/><ellipse cx="205" cy="96" rx="40" ry="24" fill="url(#warmGlow)" opacity=".8"/></g>
<line x1="205" y1="0" x2="205" y2="82" stroke="#2E2A26" stroke-width="1.2"/><rect x="201" y="80" width="8" height="6" rx="1" fill="url(#brassG)"/>
<path d="M181 108 Q181 86 205 86 Q229 86 229 108 Z" fill="url(#brassG)"/><rect x="179" y="106" width="52" height="3" rx="1.5" fill="url(#brassG)"/><ellipse cx="205" cy="110" rx="22" ry="3.2" fill="#FFF3D6"/>
<rect x="12" y="12" width="118" height="24" rx="12" fill="#EBCB86"/><text x="71" y="28" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" font-weight="600" fill="#2A2112">Your preview</text></svg>'''
