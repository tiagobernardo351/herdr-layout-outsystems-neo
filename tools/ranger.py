"""Draw the original space ranger poses for the ranger-factory layout.

Writes ranger-stand.svg, ranger-work.svg, ranger-wave.svg and drone.svg into
mods/ranger-factory/. Usage: python tools/ranger.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "mods" / "ranger-factory"

SILVER, SHADE, SUIT, RED, RED_D, GOLD, VISOR, BOOT = (
    "#8fb3c2", "#4d6b7a", "#2b3242", "#c8102e", "#9b0c22", "#f4c542", "#ffb547", "#3a2f2a")

SHADOW = '<ellipse cx="60" cy="174" rx="34" ry="5" fill="#000" opacity="0.22"/>'

CAPE = f'''
<path d="M38 62 L82 62 L96 160 C 86 166, 78 156, 70 164 C 62 170, 56 158, 48 166 C 40 170, 32 160, 24 162 Z" fill="{RED}"/>
<path d="M60 64 L82 62 L96 160 C 86 166, 78 156, 70 164 Z" fill="{RED_D}"/>'''

LEGS = f'''
<rect x="44" y="110" width="14" height="48" rx="5" fill="{SUIT}"/>
<rect x="62" y="110" width="14" height="48" rx="5" fill="{SUIT}"/>
<rect x="42" y="126" width="17" height="24" rx="5" fill="{SILVER}" stroke="{SHADE}" stroke-width="1.5"/>
<rect x="61" y="126" width="17" height="24" rx="5" fill="{SILVER}" stroke="{SHADE}" stroke-width="1.5"/>
<path d="M39 152 L59 152 L60 168 L37 168 C 36 160, 37 156, 39 152 Z" fill="{BOOT}"/>
<path d="M61 152 L81 152 C 83 156, 84 160, 83 168 L60 168 Z" fill="{BOOT}"/>
<rect x="37" y="164" width="23" height="4" rx="2" fill="{RED}"/>
<rect x="60" y="164" width="23" height="4" rx="2" fill="{RED}"/>'''

TORSO = f'''
<rect x="40" y="60" width="40" height="56" rx="10" fill="{SUIT}"/>
<path d="M43 66 C 50 62, 70 62, 77 66 L75 96 C 68 101, 52 101, 45 96 Z" fill="{SILVER}" stroke="{SHADE}" stroke-width="1.5"/>
<path d="M60 70 L60 96" stroke="{SHADE}" stroke-width="1.5"/>
<circle cx="60" cy="80" r="7" fill="{SUIT}"/>
<path d="M55 83 L60 76 L65 83" fill="none" stroke="{GOLD}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="40" y="103" width="40" height="9" rx="3" fill="{GOLD}"/>
<rect x="55" y="102" width="10" height="11" rx="2" fill="{SUIT}" stroke="{GOLD}" stroke-width="1.5"/>
<rect x="72" y="104" width="7" height="7" rx="1.5" fill="#c9a43a"/>'''

PADS = f'''
<path d="M32 74 C 30 62, 40 58, 48 62 L48 72 C 42 70, 36 72, 32 74 Z" fill="{SILVER}" stroke="{SHADE}" stroke-width="1.5"/>
<path d="M88 74 C 90 62, 80 58, 72 62 L72 72 C 78 70, 84 72, 88 74 Z" fill="{SILVER}" stroke="{SHADE}" stroke-width="1.5"/>'''

SCARF = f'''
<path d="M46 58 C 52 64, 68 64, 74 58 L76 64 C 68 70, 52 70, 44 64 Z" fill="{GOLD}"/>
<path d="M70 64 L80 82 L74 84 L66 66 Z" fill="{GOLD}"/>
<path d="M70 64 L80 82 L77 83 L68 66 Z" fill="#d9a92c"/>'''

HELMET = f'''
<rect x="52" y="52" width="16" height="10" fill="{SUIT}"/>
<line x1="83" y1="38" x2="88" y2="16" stroke="{SHADE}" stroke-width="2.5" stroke-linecap="round"/>
<circle cx="88" cy="15" r="3" fill="{RED}"/>
<circle cx="60" cy="34" r="25" fill="{SILVER}" stroke="{SHADE}" stroke-width="1.5"/>
<path d="M38 44 C 40 58, 80 58, 82 44 L82 40 L38 40 Z" fill="#7397a6" stroke="{SHADE}" stroke-width="1.5"/>
<rect x="56" y="7" width="8" height="22" rx="4" fill="{GOLD}"/>
<rect x="38" y="29" width="44" height="15" rx="7.5" fill="#1b2030"/>
<rect x="42" y="32" width="36" height="9" rx="4.5" fill="{VISOR}" opacity="0.9"/>
<rect x="45" y="33.5" width="12" height="3" rx="1.5" fill="#fff4d6" opacity="0.8"/>
<circle cx="40" cy="50" r="2" fill="{SHADE}"/><circle cx="80" cy="50" r="2" fill="{SHADE}"/>'''

def arm_down(side):
    x = 30 if side == "l" else 80
    return f'''
<rect x="{x}" y="68" width="10" height="42" rx="5" fill="{SUIT}"/>
<rect x="{x - 1}" y="90" width="12" height="15" rx="3" fill="{SILVER}" stroke="{SHADE}" stroke-width="1.5"/>
<circle cx="{x + 5}" cy="113" r="6" fill="{BOOT}"/>'''

# Right arm raised, holding a glowing app block over his head (working).
ARM_WORK = f'''
<path d="M80 70 L90 66 L100 30 L91 27 Z" fill="{SUIT}"/>
<path d="M89 46 L100 49 L97 61 L86 58 Z" fill="{SILVER}" stroke="{SHADE}" stroke-width="1.5"/>
<circle cx="96" cy="25" r="6" fill="{BOOT}"/>
<rect x="86" y="2" width="20" height="20" rx="4" fill="{RED}" stroke="{GOLD}" stroke-width="2"/>
<rect x="90" y="6" width="12" height="4" rx="2" fill="#ffffff" opacity="0.5"/>'''

# Left arm raised, open hand waving (needs you).
ARM_WAVE = f'''
<path d="M40 70 L30 66 L20 30 L29 27 Z" fill="{SUIT}"/>
<path d="M31 46 L20 49 L23 61 L34 58 Z" fill="{SILVER}" stroke="{SHADE}" stroke-width="1.5"/>
<rect x="17" y="14" width="13" height="15" rx="5" fill="{BOOT}"/>
<rect x="15" y="8" width="3" height="10" rx="1.5" fill="{BOOT}"/>
<rect x="19" y="5" width="3" height="11" rx="1.5" fill="{BOOT}"/>
<rect x="23" y="5" width="3" height="11" rx="1.5" fill="{BOOT}"/>
<rect x="27" y="7" width="3" height="10" rx="1.5" fill="{BOOT}"/>'''


def ranger(left, right):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 180">{SHADOW}{CAPE}'
            f'{LEGS}{TORSO}{left}{right}{PADS}{SCARF}{HELMET}</svg>\n')


DRONE = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 46">
<ellipse cx="20" cy="42" rx="6" ry="3" fill="#7fe0ff" opacity="0.6"/>
<path d="M14 34 L26 34 L22 40 L18 40 Z" fill="{SHADE}"/>
<line x1="20" y1="8" x2="20" y2="2" stroke="{SHADE}" stroke-width="2" stroke-linecap="round"/>
<circle cx="20" cy="2.5" r="2" fill="{RED}"/>
<circle cx="20" cy="21" r="14" fill="{SILVER}" stroke="{SHADE}" stroke-width="1.5"/>
<rect x="6" y="19" width="28" height="4" fill="{RED}"/>
<circle cx="20" cy="21" r="7" fill="#1b2030"/>
<circle cx="20" cy="21" r="4" fill="#7fe0ff"/>
<circle cx="18.5" cy="19.5" r="1.3" fill="#ffffff"/>
</svg>
'''

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "ranger-stand.svg").write_text(ranger(arm_down("l"), arm_down("r")))
(OUT / "ranger-work.svg").write_text(ranger(arm_down("l"), ARM_WORK))
(OUT / "ranger-wave.svg").write_text(ranger(ARM_WAVE, arm_down("r")))
(OUT / "drone.svg").write_text(DRONE)
print("wrote", ", ".join(p.name for p in sorted(OUT.glob("*ranger*.svg"))), "and drone.svg")
