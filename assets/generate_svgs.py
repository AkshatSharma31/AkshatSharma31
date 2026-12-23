import os
import numpy as np

os.makedirs("assets", exist_ok=True)

s = chr(47)
ns = "http:" + s + s + "www." + "w3." + "org" + s + "2000" + s + "svg"

def open_svg(h):
    return f'<svg width="900" height="{h}" viewBox="0 0 900 {h}" xmlns="{ns}">'

defs = (
    "<defs>"
    '<linearGradient id="glassRedBg" x1="0%" y1="0%" x2="100%" y2="100%">'
    '<stop offset="0%" stop-color="#33080E"/>'
    '<stop offset="50%" stop-color="#220408"/>'
    '<stop offset="100%" stop-color="#140204"/>'
    "</linearGradient>"
    '<linearGradient id="topGloss" x1="0%" y1="0%" x2="0%" y2="100%">'
    '<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.12"/>'
    '<stop offset="35%" stop-color="#FFFFFF" stop-opacity="0.02"/>'
    '<stop offset="100%" stop-color="#000000" stop-opacity="0.30"/>'
    "</linearGradient>"
    '<linearGradient id="goldCurveFill" x1="0%" y1="0%" x2="0%" y2="100%">'
    '<stop offset="0%" stop-color="#FBBF24" stop-opacity="0.38"/>'
    '<stop offset="100%" stop-color="#FBBF24" stop-opacity="0.0"/>'
    "</linearGradient>"
    "</defs>"
)

# 1. hero.svg
hero_defs = (
    "<defs>"
    '<linearGradient id="glassRedBg" x1="0%" y1="0%" x2="100%" y2="100%">'
    '<stop offset="0%" stop-color="#36080F"/>'
    '<stop offset="50%" stop-color="#220408"/>'
    '<stop offset="100%" stop-color="#140204"/>'
    "</linearGradient>"
    '<linearGradient id="topGloss" x1="0%" y1="0%" x2="0%" y2="100%">'
    '<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.12"/>'
    '<stop offset="35%" stop-color="#FFFFFF" stop-opacity="0.02"/>'
    '<stop offset="100%" stop-color="#000000" stop-opacity="0.30"/>'
    "</linearGradient>"
    '<marker id="goldArrow" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
    '<path d="M 0 1 L 10 5 L 0 9 z" fill="#FBBF24"/>'
    "</marker>"
    "</defs>"
)

hero_svg = "\n".join([
    open_svg(320),
    hero_defs,
    '<rect width="900" height="320" rx="16" fill="url(#glassRedBg)" stroke="#D97706" stroke-width="1.5"/>',
    '<rect width="900" height="320" rx="16" fill="url(#topGloss)"/>',
    '<line x1="515" y1="32" x2="515" y2="288" stroke="#5C101B" stroke-width="1" stroke-dasharray="4,4"/>',
    '<text x="40" y="54" fill="#FBBF24" font-family="monospace" font-size="13" font-weight="bold" letter-spacing="1.5">&#9679; IISER KOLKATA // CHEMICAL &amp; COMPUTATIONAL SCIENCES</text>',
    '<text x="40" y="114" fill="#FCD34D" font-family="sans-serif" font-weight="800" font-size="46">Akshat Sharma</text>',
    '<text x="40" y="152" fill="#FBBF24" font-family="monospace" font-size="16" font-weight="bold">Closed-Loop Chemist</text>',
    '<text x="40" y="182" fill="#FDE68A" font-family="sans-serif" font-size="15.5">Bridging experimental synthesis and computation in one workflow.</text>',
    '<rect x="40" y="210" width="445" height="68" rx="8" fill="#1A0306" fill-opacity="0.80" stroke="#D97706" stroke-width="1"/>',
    '<text x="58" y="238" fill="#FCD34D" font-family="monospace" font-size="12.5" font-weight="bold">DESIGN  &#8594;  SYNTHESIZE  &#8594;  AUTOMATE &amp; VALIDATE</text>',
    '<text x="58" y="260" fill="#F59E0B" font-family="sans-serif" font-size="12.5">Theory, simulation, wet-lab chemistry &amp; closed-loop execution.</text>',
    '<text x="708" y="46" fill="#D97706" font-family="monospace" font-size="11.5" font-weight="bold" text-anchor="middle" letter-spacing="1">CLOSED-LOOP RESEARCH CYCLE</text>',
    '<path d="M 785 88 Q 845 125 825 188" fill="none" stroke="#FBBF24" stroke-width="2" marker-end="url(#goldArrow)"/>',
    '<path d="M 755 238 Q 708 268 655 238" fill="none" stroke="#FBBF24" stroke-width="2" marker-end="url(#goldArrow)"/>',
    '<path d="M 590 188 Q 570 125 630 88" fill="none" stroke="#FBBF24" stroke-width="2" marker-end="url(#goldArrow)"/>',
    '<circle cx="708" cy="168" r="52" fill="none" stroke="#78350F" stroke-width="1" stroke-dasharray="3,3"/>',
    '<text x="708" y="165" fill="#F59E0B" font-family="monospace" font-size="10" font-weight="bold" text-anchor="middle">ITERATIVE</text>',
    '<text x="708" y="178" fill="#F59E0B" font-family="monospace" font-size="10" font-weight="bold" text-anchor="middle">FEEDBACK</text>',
    '<rect x="628" y="64" width="160" height="44" rx="8" fill="#2B060C" stroke="#FBBF24" stroke-width="1.5"/>',
    '<text x="708" y="84" fill="#FCD34D" font-family="monospace" font-size="12" font-weight="bold" text-anchor="middle">COMPUTATION</text>',
    '<text x="708" y="99" fill="#F59E0B" font-family="sans-serif" font-size="10" text-anchor="middle">Theory &#183; DFT &#183; MD &#183; ML</text>',
    '<rect x="742" y="192" width="136" height="46" rx="8" fill="#2B060C" stroke="#FBBF24" stroke-width="1.5"/>',
    '<text x="810" y="212" fill="#FCD34D" font-family="monospace" font-size="11.5" font-weight="bold" text-anchor="middle">EXPERIMENTAL</text>',
    '<text x="810" y="227" fill="#F59E0B" font-family="sans-serif" font-size="10" text-anchor="middle">Synthesis &amp; Materials</text>',
    '<rect x="536" y="192" width="144" height="46" rx="8" fill="#2B060C" stroke="#FBBF24" stroke-width="1.5"/>',
    '<text x="608" y="211" fill="#FCD34D" font-family="monospace" font-size="11" font-weight="bold" text-anchor="middle">ROBOTIC EXECUTION</text>',
    '<text x="608" y="226" fill="#F59E0B" font-family="sans-serif" font-size="10" text-anchor="middle">&amp; Characterization</text>',
    "</svg>",
])


# 2. status.svg
status_svg = "\n".join([
    open_svg(185),
    defs,
    '<rect width="900" height="185" rx="14" fill="url(#glassRedBg)" stroke="#D97706" stroke-width="1.5"/>',
    '<rect width="900" height="185" rx="14" fill="url(#topGloss)"/>',
    '<text x="30" y="32" fill="#FBBF24" font-family="monospace" font-size="12" font-weight="bold" letter-spacing="1">&#9679; SYSTEM TELEMETRY // RESEARCH PROFILE</text>',
    '<line x1="30" y1="44" x2="870" y2="44" stroke="#92400E" stroke-width="1"/>',

    # Column 1
    '<text x="30" y="70" fill="#D97706" font-family="monospace" font-size="11">AFFILIATION</text>',
    '<text x="30" y="90" fill="#FCD34D" font-family="sans-serif" font-weight="600" font-size="14">IISER Kolkata (BS-MS \'28)</text>',
    '<text x="30" y="108" fill="#F59E0B" font-family="sans-serif" font-size="12">Major: Chemistry | Minor: Comp. &amp; Data Sci.</text>',
    '<text x="30" y="136" fill="#FBBF24" font-family="monospace" font-size="11.5">&#9733; Reliance Foundation Scholar</text>',

    '<line x1="295" y1="58" x2="295" y2="168" stroke="#92400E" stroke-width="1"/>',

    # Column 2
    '<text x="312" y="70" fill="#D97706" font-family="monospace" font-size="11">PRIMARY DOMAINS</text>',
    '<text x="312" y="90" fill="#FCD34D" font-family="sans-serif" font-weight="600" font-size="13.5">Computational &amp; Experimental Physical Chem.</text>',
    '<text x="312" y="110" fill="#FDE68A" font-family="sans-serif" font-size="11.5">&#8226; Variational Information Theory (Core-Halo)</text>',
    '<text x="312" y="128" fill="#FDE68A" font-family="sans-serif" font-size="11.5">&#8226; Polyelectrolyte/Protein MD &amp; Manning Theory</text>',
    '<text x="312" y="146" fill="#FDE68A" font-family="sans-serif" font-size="11.5">&#8226; QTAIM Electron-Density Topology (QAI)</text>',
    '<text x="312" y="164" fill="#FDE68A" font-family="sans-serif" font-size="11.5">&#8226; DFT &amp; xTB Electronic Structure (Zintl Clusters)</text>',

    '<line x1="650" y1="58" x2="650" y2="168" stroke="#92400E" stroke-width="1"/>',

    # Column 3
    '<text x="668" y="70" fill="#D97706" font-family="monospace" font-size="11">CURRENT DIRECTIVE</text>',
    '<text x="668" y="90" fill="#FCD34D" font-family="sans-serif" font-weight="600" font-size="13.5">Open to Research Collaborations</text>',
    '<text x="668" y="110" fill="#FDE68A" font-family="sans-serif" font-size="11.5">&#8226; Summer 2027 Exchange</text>',
    '<text x="668" y="128" fill="#FDE68A" font-family="sans-serif" font-size="11.5">&#8226; Master Thesis 2027-2028</text>',
    '<text x="668" y="146" fill="#FDE68A" font-family="sans-serif" font-size="11.5">&#8226; Fall 2028 PhD Track</text>',
    '<text x="668" y="164" fill="#F59E0B" font-family="monospace" font-size="11">as23ms078@iiserkol.ac.in</text>',
    "</svg>",
])


# 3. trajectory.svg
exp_nodes = [
    (115, "Phase Transitions", "Paracetamol &amp; Ibuprofen", False),
    (338, "Polyoxometalates", "Mo154 &amp; Mo176 Rings", False),
    (562, "NHC &amp; POPs", "Porous Organic Polymers", False),
    (785, "Photocatalysis", "Soft-Oxometalate Systems", True),
]

comp_nodes = [
    (78, "DFT Analysis", "Zintl Clusters", False),
    (227, "Quantum Assembly", "Molecular Complexity", False),
    (376, "Core-Halo Theory", "Statistical Complexity", False),
    (525, "HEWL Lysozyme MD", "Info-Theoretic Trajectory", False),
    (674, "Manning Theory", "Info-Theoretic Model", False),
    (822, "DNA MD (xi = 1)", "Manning Condensation", True),
]

traj_list = [
    open_svg(315),
    defs,
    '<rect width="900" height="315" rx="14" fill="url(#glassRedBg)" stroke="#D97706" stroke-width="1.5"/>',
    '<rect width="900" height="315" rx="14" fill="url(#topGloss)"/>',
    '<text x="30" y="34" fill="#FBBF24" font-family="monospace" font-size="12.5" font-weight="bold" letter-spacing="1.2">&#9670; DUAL-TRACK RESEARCH ARCHITECTURE // SYNTHESIS &amp; THEORY</text>',
    '<line x1="30" y1="46" x2="870" y2="46" stroke="#92400E" stroke-width="1"/>',
    '<rect x="30" y="62" width="185" height="22" rx="4" fill="#3B0910" stroke="#FBBF24" stroke-width="1"/>',
    '<text x="122" y="77" fill="#FCD34D" font-family="monospace" font-size="10.5" font-weight="bold" text-anchor="middle">TRACK I // EXPERIMENTAL</text>',
    '<line x1="115" y1="115" x2="785" y2="115" stroke="#F59E0B" stroke-width="2.5"/>',
]

for cx, title, sub, active in exp_nodes:
    fill = "#FBBF24" if active else "#220408"
    traj_list.append(f'<circle cx="{cx}" cy="115" r="7.5" fill="{fill}" stroke="#FCD34D" stroke-width="3"/>')
    traj_list.append(f'<text x="{cx}" y="138" fill="#FCD34D" font-family="sans-serif" font-weight="600" font-size="12" text-anchor="middle">{title}</text>')
    traj_list.append(f'<text x="{cx}" y="154" fill="#F59E0B" font-family="sans-serif" font-size="10.5" text-anchor="middle">{sub}</text>')

traj_list.extend([
    '<line x1="30" y1="175" x2="870" y2="175" stroke="#5C101B" stroke-width="1" stroke-dasharray="4,4"/>',
    '<rect x="30" y="188" width="245" height="22" rx="4" fill="#3B0910" stroke="#FBBF24" stroke-width="1"/>',
    '<text x="152" y="203" fill="#FCD34D" font-family="monospace" font-size="10.5" font-weight="bold" text-anchor="middle">TRACK II // THEORY &amp; COMPUTATION</text>',
    '<line x1="78" y1="242" x2="822" y2="242" stroke="#D97706" stroke-width="2" stroke-dasharray="5,3"/>',
])

for cx, title, sub, active in comp_nodes:
    fill = "#FBBF24" if active else "#220408"
    traj_list.append(f'<circle cx="{cx}" cy="242" r="7" fill="{fill}" stroke="#FBBF24" stroke-width="2.5"/>')
    traj_list.append(f'<text x="{cx}" y="264" fill="#FCD34D" font-family="sans-serif" font-weight="600" font-size="11" text-anchor="middle">{title}</text>')
    traj_list.append(f'<text x="{cx}" y="279" fill="#F59E0B" font-family="sans-serif" font-size="9.5" text-anchor="middle">{sub}</text>')

traj_list.append("</svg>")
trajectory_svg = "\n".join(traj_list)

# 4. divider.svg (Large 900x64 Divider with Center Arc Reactor)
arc_defs = (
    "<defs>"
    '<radialGradient id="arcGlow" cx="50%" cy="50%" r="50%">'
    '<stop offset="0%" stop-color="#FEF3C7" stop-opacity="0.95"/>'
    '<stop offset="45%" stop-color="#FBBF24" stop-opacity="0.65"/>'
    '<stop offset="75%" stop-color="#D97706" stop-opacity="0.20"/>'
    '<stop offset="100%" stop-color="#140204" stop-opacity="0.0"/>'
    "</radialGradient>"
    '<linearGradient id="wingLeft" x1="0%" y1="50%" x2="100%" y2="50%">'
    '<stop offset="0%" stop-color="#5C101B" stop-opacity="0.1"/>'
    '<stop offset="60%" stop-color="#D97706" stop-opacity="0.8"/>'
    '<stop offset="100%" stop-color="#FBBF24" stop-opacity="1.0"/>'
    "</linearGradient>"
    '<linearGradient id="wingRight" x1="0%" y1="50%" x2="100%" y2="50%">'
    '<stop offset="0%" stop-color="#FBBF24" stop-opacity="1.0"/>'
    '<stop offset="40%" stop-color="#D97706" stop-opacity="0.8"/>'
    '<stop offset="100%" stop-color="#5C101B" stop-opacity="0.1"/>'
    "</linearGradient>"
    "</defs>"
)

divider_svg = "\n".join([
    open_svg(64),
    arc_defs,
    # Ambient Reactor Glow
    '<circle cx="450" cy="32" r="30" fill="url(#arcGlow)"/>',

    # Left & Right Energy Wings (Double Lines + Tech Nodes)
    '<line x1="20" y1="30" x2="405" y2="30" stroke="url(#wingLeft)" stroke-width="2"/>',
    '<line x1="80" y1="35" x2="408" y2="35" stroke="#78350F" stroke-width="1"/>',
    '<polygon points="392,27 406,30 392,33" fill="#FBBF24"/>',

    '<line x1="495" y1="30" x2="880" y2="30" stroke="url(#wingRight)" stroke-width="2"/>',
    '<line x1="492" y1="35" x2="820" y2="35" stroke="#78350F" stroke-width="1"/>',
    '<polygon points="508,27 494,30 508,33" fill="#FBBF24"/>',

    # Arc Reactor Outer Housing Ring
    '<circle cx="450" cy="32" r="24" fill="#1A0306" stroke="#D97706" stroke-width="2"/>',
    '<circle cx="450" cy="32" r="20" fill="none" stroke="#FBBF24" stroke-width="1.5" stroke-dasharray="6,3"/>',

    # 10 Segmented Copper/Gold Coils around the Ring
    '<circle cx="450" cy="32" r="16.5" fill="none" stroke="#F59E0B" stroke-width="3" stroke-dasharray="4.2,6.1"/>',

    # Triangular Core Frame (Mark VI / Mark LXXXV Style)
    '<polygon points="450,45 437,23 463,23" fill="#2B060C" stroke="#FCD34D" stroke-width="1.8" stroke-linejoin="round"/>',

    # Inner Glowing Triangular Core
    '<polygon points="450,40 441,25 459,25" fill="#FBBF24"/>',
    '<circle cx="450" cy="30" r="3.5" fill="#FFFBEB"/>',
    "</svg>",
])


files = {
    "assets/hero.svg": hero_svg,
    "assets/status.svg": status_svg,
    "assets/trajectory.svg": trajectory_svg,
    "assets/divider.svg": divider_svg,
}

for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("OK:", path, "->", content.splitlines()[0])
