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
x = np.linspace(-4, 4, 400)
y = 0.85 * np.exp(-(x**2) / (2 * 0.28**2)) + 0.14 * np.exp(-(x**2) / (2 * 2.2**2))
px = 540 + (x + 4) / 8 * 320
py = 190 - (y / 1.05) * 145
pts = " ".join(f"{xi:.1f},{yi:.1f}" for xi, yi in zip(px, py))
area_pts = f"540.0,190.0 {pts} 860.0,190.0"

hero_svg = "\n".join([
    open_svg(230),
    defs,
    '<rect width="900" height="230" rx="14" fill="url(#glassRedBg)" stroke="#D97706" stroke-width="1.5"/>',
    '<rect width="900" height="230" rx="14" fill="url(#topGloss)"/>',
    '<g stroke="#5C101B" stroke-width="1">',
    '<line x1="540" y1="70" x2="860" y2="70"/>',
    '<line x1="540" y1="110" x2="860" y2="110"/>',
    '<line x1="540" y1="150" x2="860" y2="150"/>',
    '<line x1="540" y1="190" x2="860" y2="190"/>',
    '<line x1="700" y1="40" x2="700" y2="190" stroke-dasharray="4,4"/>',
    "</g>",
    f'<polygon points="{area_pts}" fill="url(#goldCurveFill)"/>',
    f'<polyline points="{pts}" fill="none" stroke="#FBBF24" stroke-width="2.5"/>',
    '<text x="708" y="55" fill="#FCD34D" font-family="monospace" font-size="11" font-weight="bold">CORE (xi &gt;= 1)</text>',
    '<text x="775" y="162" fill="#D97706" font-family="monospace" font-size="10">DIFFUSE HALO</text>',
    '<text x="545" y="208" fill="#B45309" font-family="monospace" font-size="10">p*(x) - CORE-HALO COMPLEXITY MAXIMIZER</text>',
    '<text x="40" y="48" fill="#FBBF24" font-family="monospace" font-size="12.5" letter-spacing="1.5">&#9679; IISER KOLKATA // STATISTICAL &amp; MOLECULAR COMPLEXITY</text>',
    '<text x="40" y="96" fill="#FCD34D" font-family="sans-serif" font-weight="700" font-size="38">Akshat Sharma</text>',
    '<text x="40" y="130" fill="#F59E0B" font-family="sans-serif" font-size="15.5">BS-MS Researcher &#183; Chemical &amp; Computational Sciences</text>',
    '<rect x="40" y="155" width="465" height="36" rx="6" fill="#1A0306" fill-opacity="0.75" stroke="#D97706"/>',
    '<text x="54" y="178" fill="#FDE68A" font-family="monospace" font-size="12">"Information organizes matter. I build the math that explains why."</text>',
    "</svg>",
])

# 2. status.svg
status_svg = "\n".join([
    open_svg(165),
    defs,
    '<rect width="900" height="165" rx="14" fill="url(#glassRedBg)" stroke="#D97706" stroke-width="1.5"/>',
    '<rect width="900" height="165" rx="14" fill="url(#topGloss)"/>',
    '<text x="30" y="32" fill="#FBBF24" font-family="monospace" font-size="12" font-weight="bold" letter-spacing="1">&#9679; SYSTEM TELEMETRY // RESEARCH PROFILE</text>',
    '<line x1="30" y1="44" x2="870" y2="44" stroke="#92400E" stroke-width="1"/>',
    '<text x="30" y="70" fill="#D97706" font-family="monospace" font-size="11">AFFILIATION</text>',
    '<text x="30" y="90" fill="#FCD34D" font-family="sans-serif" font-weight="600" font-size="14">IISER Kolkata (BS-MS \'28)</text>',
    '<text x="30" y="108" fill="#F59E0B" font-family="sans-serif" font-size="12">Major: Chemistry | Minor: Comp. &amp; Data Sci.</text>',
    '<text x="30" y="136" fill="#FBBF24" font-family="monospace" font-size="11.5">&#9733; Reliance Foundation Scholar</text>',
    '<line x1="315" y1="58" x2="315" y2="145" stroke="#92400E" stroke-width="1"/>',
    '<text x="335" y="70" fill="#D97706" font-family="monospace" font-size="11">PRIMARY DOMAINS</text>',
    '<text x="335" y="90" fill="#FCD34D" font-family="sans-serif" font-weight="600" font-size="14">Statistical &amp; Molecular Complexity</text>',
    '<text x="335" y="110" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Variational Information Theory (Core-Halo)</text>',
    '<text x="335" y="128" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Polyelectrolyte MD &amp; Manning Condensation</text>',
    '<text x="335" y="146" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; QTAIM Electron-Density Topology (Ap)</text>',
    '<line x1="635" y1="58" x2="635" y2="145" stroke="#92400E" stroke-width="1"/>',
    '<text x="655" y="70" fill="#D97706" font-family="monospace" font-size="11">CURRENT DIRECTIVE</text>',
    '<text x="655" y="90" fill="#FCD34D" font-family="sans-serif" font-weight="600" font-size="14">Open to Research Collaborations</text>',
    '<text x="655" y="110" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Summer 2027 Exchange (Solvation / StatMech)</text>',
    '<text x="655" y="128" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Fall 2028 PhD Track (Complex Systems)</text>',
    '<text x="655" y="146" fill="#F59E0B" font-family="monospace" font-size="11">as23ms078@iiserkol.ac.in</text>',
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

# 4. divider.svg
divider_svg = "\n".join([
    open_svg(24),
    '<line x1="0" y1="12" x2="410" y2="12" stroke="#78350F" stroke-width="1.5"/>',
    '<circle cx="435" cy="12" r="2.5" fill="#F59E0B" opacity="0.7"/>',
    '<circle cx="450" cy="12" r="3.5" fill="#FBBF24"/>',
    '<circle cx="465" cy="12" r="2.5" fill="#F59E0B" opacity="0.7"/>',
    '<line x1="490" y1="12" x2="900" y2="12" stroke="#78350F" stroke-width="1.5"/>',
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
