import os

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
    "</defs>"
)

# 1. publications.svg (Publications & Active Research Card)
pub_svg = "\n".join([
    open_svg(330),
    defs,
    '<rect width="900" height="330" rx="14" fill="url(#glassRedBg)" stroke="#D97706" stroke-width="1.5"/>',
    '<rect width="900" height="330" rx="14" fill="url(#topGloss)"/>',
    '<text x="30" y="34" fill="#FBBF24" font-family="monospace" font-size="12.5" font-weight="bold" letter-spacing="1.2">&#9670; PUBLICATIONS, PREPRINTS &amp; ACTIVE MODULES</text>',
    '<line x1="30" y1="46" x2="870" y2="46" stroke="#92400E" stroke-width="1"/>',

    # Entry 1
    '<rect x="30" y="60" width="95" height="22" rx="4" fill="#3B0910" stroke="#FBBF24" stroke-width="1"/>',
    '<text x="77" y="75" fill="#FCD34D" font-family="monospace" font-size="10.5" font-weight="bold" text-anchor="middle">PUBLISHED</text>',
    '<text x="140" y="75" fill="#FCD34D" font-family="sans-serif" font-weight="700" font-size="13.5">Quantifying the Physical Complexity of Chemical Architectures via Electron-Density Topology</text>',
    '<text x="140" y="94" fill="#F59E0B" font-family="sans-serif" font-size="12">Akshat Sharma &#183; Journal of Molecular Modeling 32, 444 (2026) &#183; DOI: 10.1007/s00894-026-07017-7</text>',

    '<line x1="30" y1="110" x2="870" y2="110" stroke="#5C101B" stroke-width="1" stroke-dasharray="3,3"/>',

    # Entry 2
    '<rect x="30" y="124" width="95" height="22" rx="4" fill="#3B0910" stroke="#FBBF24" stroke-width="1"/>',
    '<text x="77" y="139" fill="#FCD34D" font-family="monospace" font-size="10.5" font-weight="bold" text-anchor="middle">PREPRINT</text>',
    '<text x="140" y="139" fill="#FCD34D" font-family="sans-serif" font-weight="700" font-size="13.5">A Unified Discrete and Continuous Theory of Core-Halo Complexity Maximizers</text>',
    '<text x="140" y="158" fill="#F59E0B" font-family="sans-serif" font-size="12">Akshat Sharma &#183; arXiv:2607.17907 (2026) &#183; Presented at CMMSSP 2026</text>',

    '<line x1="30" y1="174" x2="870" y2="174" stroke="#5C101B" stroke-width="1" stroke-dasharray="3,3"/>',

    # Entry 3
    '<rect x="30" y="188" width="95" height="22" rx="4" fill="#3B0910" stroke="#F59E0B" stroke-width="1"/>',
    '<text x="77" y="203" fill="#FDE68A" font-family="monospace" font-size="10.5" font-weight="bold" text-anchor="middle">ACTIVE MD</text>',
    '<text x="140" y="203" fill="#FCD34D" font-family="sans-serif" font-weight="700" font-size="13.5">Molecular Dynamics &amp; Information-Theoretic Investigation of Manning Condensation on DNA</text>',
    '<text x="140" y="222" fill="#F59E0B" font-family="sans-serif" font-size="12">Explicit SPC/E GROMACS (NaCl / MgCl2) &#183; Vectorized MDAnalysis Curvilinear Cylindrical Profiles</text>',

    '<line x1="30" y1="238" x2="870" y2="238" stroke="#5C101B" stroke-width="1" stroke-dasharray="3,3"/>',

    # Entry 4
    '<rect x="30" y="252" width="95" height="22" rx="4" fill="#3B0910" stroke="#F59E0B" stroke-width="1"/>',
    '<text x="77" y="267" fill="#FDE68A" font-family="monospace" font-size="10.5" font-weight="bold" text-anchor="middle">SYNTHESIS</text>',
    '<text x="140" y="267" fill="#FCD34D" font-family="sans-serif" font-weight="700" font-size="13.5">Polyoxometalate Self-Assembly, NHC Porous Organic Polymers &amp; Photocatalysis</text>',
    '<text x="140" y="286" fill="#F59E0B" font-family="sans-serif" font-size="12">Mo132 / Mo154 / Mo176 Rings &#183; Air-Sensitive Schlenk Synthesis &#183; SAXS, DLS &amp; Polarimetry</text>',
    "</svg>",
])

# 2. arsenal.svg (4-Column Technical Arsenal Card)
arsenal_svg = "\n".join([
    open_svg(235),
    defs,
    '<rect width="900" height="235" rx="14" fill="url(#glassRedBg)" stroke="#D97706" stroke-width="1.5"/>',
    '<rect width="900" height="235" rx="14" fill="url(#topGloss)"/>',
    '<text x="30" y="34" fill="#FBBF24" font-family="monospace" font-size="12.5" font-weight="bold" letter-spacing="1.2">&#9670; TECHNICAL ARSENAL // COMPUTATIONAL &amp; EXPERIMENTAL STACK</text>',
    '<line x1="30" y1="46" x2="870" y2="46" stroke="#92400E" stroke-width="1"/>',

    # Col 1: Simulation & QM
    '<text x="30" y="72" fill="#FBBF24" font-family="monospace" font-size="11.5" font-weight="bold">[01] SIMULATION &amp; QM</text>',
    '<text x="30" y="96" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; GROMACS (MD)</text>',
    '<text x="30" y="116" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; MDAnalysis Pipelines</text>',
    '<text x="30" y="136" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; ORCA 6.0 &amp; xTB (DFT)</text>',
    '<text x="30" y="156" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Multiwfn (QTAIM)</text>',
    '<text x="30" y="176" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Avogadro &amp; Mercury</text>',

    '<line x1="235" y1="58" x2="235" y2="210" stroke="#5C101B" stroke-width="1"/>',

    # Col 2: Programming & Math
    '<text x="255" y="72" fill="#FBBF24" font-family="monospace" font-size="11.5" font-weight="bold">[02] COMPUTING &amp; DATA</text>',
    '<text x="255" y="96" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Python (NumPy, SciPy)</text>',
    '<text x="255" y="116" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; C &amp; Linux / Bash</text>',
    '<text x="255" y="136" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Variational Solvers</text>',
    '<text x="255" y="156" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Time-Series &amp; Simplex</text>',
    '<text x="255" y="176" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; LaTeX &amp; Origin</text>',

    '<line x1="455" y1="58" x2="455" y2="210" stroke="#5C101B" stroke-width="1"/>',

    # Col 3: Experimental Synthesis
    '<text x="475" y="72" fill="#FBBF24" font-family="monospace" font-size="11.5" font-weight="bold">[03] WET-LAB SYNTHESIS</text>',
    '<text x="475" y="96" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Polyoxometalates</text>',
    '<text x="475" y="116" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Air-Sensitive Schlenk</text>',
    '<text x="475" y="136" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; NHC Ligands &amp; POPs</text>',
    '<text x="475" y="156" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Photocatalysis</text>',
    '<text x="475" y="176" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Phase Transitions</text>',

    '<line x1="675" y1="58" x2="675" y2="210" stroke="#5C101B" stroke-width="1"/>',

    # Col 4: Characterization
    '<text x="695" y="72" fill="#FBBF24" font-family="monospace" font-size="11.5" font-weight="bold">[04] CHARACTERIZATION</text>',
    '<text x="695" y="96" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; SAXS &amp; DLS Scattering</text>',
    '<text x="695" y="116" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; Mueller Polarimetry</text>',
    '<text x="695" y="136" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; PXRD &amp; SCXRD (Olex2)</text>',
    '<text x="695" y="156" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; NMR Spectroscopy</text>',
    '<text x="695" y="176" fill="#FDE68A" font-family="sans-serif" font-size="12">&#8226; UV-Vis &amp; Raman</text>',
    "</svg>",
])

for path, content in [("assets/publications.svg", pub_svg), ("assets/arsenal.svg", arsenal_svg)]:
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Generated:", path)
