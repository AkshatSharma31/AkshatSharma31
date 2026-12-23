import os
import numpy as np

os.makedirs("assets", exist_ok=True)

# 1. Generate hero.svg (Core-Halo Distribution + Header)
x = np.linspace(-4, 4, 400)
y_core = 0.85 * np.exp(-(x**2) / (2 * 0.28**2))
y_halo = 0.14 * np.exp(-(x**2) / (2 * 2.2**2))
y = y_core + y_halo

px = 540 + (x + 4) / 8 * 320
py = 190 - (y / 1.05) * 145
points = " ".join(f"{xi:.1f},{yi:.1f}" for xi, yi in zip(px, py))
area_points = f"540.0,190.0 {points} 860.0,190.0"

hero_svg = f"""<svg width="900" height="230" viewBox="0 0 900 230" xmlns="http://w3.org">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0D1117"/>
      <stop offset="100%" stop-color="#131922"/>
    </linearGradient>
    <linearGradient id="curveFill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#00FF66" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#00FF66" stop-opacity="0.0"/>
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="2.5" result="coloredBlur"/>
      <feMerge>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <rect width="900" height="230" rx="12" fill="url(#bg)" stroke="#21262D" stroke-width="1.5"/>

  <g stroke="#1E2530" stroke-width="1">
    <line x1="540" y1="70" x2="860" y2="70"/>
    <line x1="540" y1="110" x2="860" y2="110"/>
    <line x1="540" y1="150" x2="860" y2="150"/>
    <line x1="540" y1="190" x2="860" y2="190"/>
    <line x1="700" y1="40" x2="700" y2="190" stroke-dasharray="4,4"/>
  </g>

  <polygon points="{area_points}" fill="url(#curveFill)"/>
  <polyline points="{points}" fill="none" stroke="#00FF66" stroke-width="2.5" filter="url(#glow)"/>
  
  <text x="708" y="55" fill="#00FF66" font-family="monospace" font-size="11">CORE (ξ ≥ 1)</text>
  <text x="780" y="162" fill="#8B949E" font-family="monospace" font-size="10">DIFFUSE HALO</text>
  <text x="545" y="208" fill="#484F58" font-family="monospace" font-size="10">p*(x) · CORE–HALO COMPLEXITY MAXIMIZER</text>

  <text x="40" y="48" fill="#00FF66" font-family="monospace" font-size="13" letter-spacing="1.5">● IISER KOLKATA // STATISTICAL &amp; MOLECULAR COMPLEXITY</text>
  <text x="40" y="96" fill="#F0F6FC" font-family="system-ui, -apple-system, sans-serif" font-weight="700" font-size="38">Akshat Sharma</text>
  <text x="40" y="130" fill="#8B949E" font-family="system-ui, -apple-system, sans-serif" font-size="16">BS–MS Researcher · Chemical &amp; Computational Sciences</text>
  
  <rect x="40" y="155" width="465" height="36" rx="6" fill="#161B22" stroke="#30363D"/>
  <text x="54" y="178" fill="#C9D1D9" font-family="monospace" font-size="12.5">"Information organizes matter. I build the math that explains why."</text>
</svg>
"""

with open("assets/hero.svg", "w", encoding="utf-8") as f:
    f.write(hero_svg)

# 2. Generate status.svg (Academic Status & Focus Card)
status_svg = """<svg width="900" height="165" viewBox="0 0 900 165" xmlns="http://w3.org">
  <rect width="900" height="165" rx="10" fill="#0D1117" stroke="#21262D" stroke-width="1.5"/>
  
  <text x="30" y="32" fill="#00FF66" font-family="monospace" font-size="12" letter-spacing="1">● SYSTEM STATUS // RESEARCH PROFILE</text>
  <line x1="30" y1="44" x2="870" y2="44" stroke="#21262D" stroke-width="1"/>

  <!-- Column 1 -->
  <text x="30" y="70" fill="#8B949E" font-family="monospace" font-size="11">AFFILIATION</text>
  <text x="30" y="90" fill="#F0F6FC" font-family="sans-serif" font-weight="600" font-size="14">IISER Kolkata (BS–MS '28)</text>
  <text x="30" y="108" fill="#8B949E" font-family="sans-serif" font-size="12">Major: Chemistry | Minor: Comp. &amp; Data Sci.</text>
  <text x="30" y="136" fill="#38BDF8" font-family="monospace" font-size="11.5">★ Reliance Foundation Scholar</text>

  <!-- Divider 1 -->
  <line x1="315" y1="58" x2="315" y2="145" stroke="#21262D" stroke-width="1"/>

  <!-- Column 2 -->
  <text x="335" y="70" fill="#8B949E" font-family="monospace" font-size="11">PRIMARY DOMAINS</text>
  <text x="335" y="90" fill="#F0F6FC" font-family="sans-serif" font-weight="600" font-size="14">Statistical &amp; Molecular Complexity</text>
  <text x="335" y="110" fill="#C9D1D9" font-family="sans-serif" font-size="12">• Variational Information Theory (Core–Halo)</text>
  <text x="335" y="128" fill="#C9D1D9" font-family="sans-serif" font-size="12">• Polyelectrolyte MD &amp; Manning Condensation</text>
  <text x="335" y="146" fill="#C9D1D9" font-family="sans-serif" font-size="12">• QTAIM Electron-Density Topology (Aρ)</text>

  <!-- Divider 2 -->
  <line x1="635" y1="58" x2="635" y2="145" stroke="#21262D" stroke-width="1"/>

  <!-- Column 3 -->
  <text x="655" y="70" fill="#8B949E" font-family="monospace" font-size="11">CURRENT DIRECTIVE</text>
  <text x="655" y="90" fill="#00FF66" font-family="sans-serif" font-weight="600" font-size="14">Open to Research Collaborations</text>
  <text x="655" y="110" fill="#C9D1D9" font-family="sans-serif" font-size="12">• Summer 2027 Exchange (Solvation / StatMech)</text>
  <text x="655" y="128" fill="#C9D1D9" font-family="sans-serif" font-size="12">• Fall 2028 PhD Track (Complex Systems)</text>
  <text x="655" y="146" fill="#8B949E" font-family="monospace" font-size="11">as23ms078@iiserkol.ac.in</text>
</svg>
"""

with open("assets/status.svg", "w", encoding="utf-8") as f:
    f.write(status_svg)

# 3. Generate trajectory.svg (Research Evolution Map)
trajectory_svg = """<svg width="900" height="190" viewBox="0 0 900 190" xmlns="http://w3.org">
  <rect width="900" height="190" rx="10" fill="#0D1117" stroke="#21262D" stroke-width="1.5"/>
  <text x="30" y="34" fill="#8B949E" font-family="monospace" font-size="12" letter-spacing="1">RESEARCH TRAJECTORY // FROM SYNTHETIC CLUSTERS TO STATISTICAL COMPLEXITY</text>
  
  <line x1="110" y1="95" x2="790" y2="95" stroke="#30363D" stroke-width="2.5"/>
  <line x1="110" y1="95" x2="790" y2="95" stroke="#00FF66" stroke-width="2" stroke-dasharray="6,4"/>

  <circle cx="110" cy="95" r="8" fill="#0D1117" stroke="#38BDF8" stroke-width="3"/>
  <text x="110" y="72" fill="#38BDF8" font-family="monospace" font-size="11" text-anchor="middle">2023–2025</text>
  <text x="110" y="125" fill="#F0F6FC" font-family="sans-serif" font-weight="600" font-size="13" text-anchor="middle">POM Self-Assembly</text>
  <text x="110" y="143" fill="#8B949E" font-family="sans-serif" font-size="11" text-anchor="middle">Mo₁₃₂ / Mo₁₅₄ &amp; SAXS</text>

  <circle cx="335" cy="95" r="8" fill="#0D1117" stroke="#00FF66" stroke-width="3"/>
  <text x="335" y="72" fill="#00FF66" font-family="monospace" font-size="11" text-anchor="middle">EARLY 2026</text>
  <text x="335" y="125" fill="#F0F6FC" font-family="sans-serif" font-weight="600" font-size="13" text-anchor="middle">Quantum Assembly (Aρ)</text>
  <text x="335" y="143" fill="#8B949E" font-family="sans-serif" font-size="11" text-anchor="middle">J. Mol. Model. (QTAIM)</text>

  <circle cx="565" cy="95" r="8" fill="#0D1117" stroke="#00FF66" stroke-width="3"/>
  <text x="565" y="72" fill="#00FF66" font-family="monospace" font-size="11" text-anchor="middle">MID 2026</text>
  <text x="565" y="125" fill="#F0F6FC" font-family="sans-serif" font-weight="600" font-size="13" text-anchor="middle">Core–Halo Theorem</text>
  <text x="565" y="143" fill="#8B949E" font-family="sans-serif" font-size="11" text-anchor="middle">arXiv:2607.17907</text>

  <circle cx="790" cy="95" r="9" fill="#00FF66"/>
  <text x="790" y="72" fill="#00FF66" font-family="monospace" font-size="11" font-weight="bold" text-anchor="middle">ACTIVE</text>
  <text x="790" y="125" fill="#F0F6FC" font-family="sans-serif" font-weight="600" font-size="13" text-anchor="middle">Manning Condensation</text>
  <text x="790" y="143" fill="#8B949E" font-family="sans-serif" font-size="11" text-anchor="middle">DNA MD &amp; Variational ξ=1</text>
</svg>
"""

with open("assets/trajectory.svg", "w", encoding="utf-8") as f:
    f.write(trajectory_svg)

# 4. Generate divider.svg
divider_svg = """<svg width="900" height="24" viewBox="0 0 900 24" xmlns="http://w3.org">
  <line x1="0" y1="12" x2="410" y2="12" stroke="#21262D" stroke-width="1.5"/>
  <circle cx="435" cy="12" r="2.5" fill="#00FF66" opacity="0.6"/>
  <circle cx="450" cy="12" r="3.5" fill="#00FF66"/>
  <circle cx="465" cy="12" r="2.5" fill="#00FF66" opacity="0.6"/>
  <line x1="490" y1="12" x2="900" y2="12" stroke="#21262D" stroke-width="1.5"/>
</svg>
"""

with open("assets/divider.svg", "w", encoding="utf-8") as f:
    f.write(divider_svg)

print("Success! Created hero.svg, status.svg, trajectory.svg, and divider.svg inside assets/")
