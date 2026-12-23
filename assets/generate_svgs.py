import os
import numpy as np

os.makedirs("assets", exist_ok=True)

# 1. Generate hero.svg (Core-Halo Distribution + Terminal Aesthetic)
x = np.linspace(-4, 4, 400)
# Core-Halo probability distribution curve: sharp localized core + diffuse halo
y_core = 0.85 * np.exp(-(x**2) / (2 * 0.28**2))
y_halo = 0.14 * np.exp(-(x**2) / (2 * 2.2**2))
y = y_core + y_halo

# Map math coordinates to SVG pixel coordinates (right side of banner: x from 540 to 860, y from 40 to 190)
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

  <!-- Card Background -->
  <rect width="900" height="230" rx="12" fill="url(#bg)" stroke="#21262D" stroke-width="1.5"/>

  <!-- Subtle Grid on Right -->
  <g stroke="#1E2530" stroke-width="1">
    <line x1="540" y1="70" x2="860" y2="70"/>
    <line x1="540" y1="110" x2="860" y2="110"/>
    <line x1="540" y1="150" x2="860" y2="150"/>
    <line x1="540" y1="190" x2="860" y2="190"/>
    <line x1="700" y1="40" x2="700" y2="190" stroke-dasharray="4,4"/>
  </g>

  <!-- Core-Halo Distribution Plot -->
  <polygon points="{area_points}" fill="url(#curveFill)"/>
  <polyline points="{points}" fill="none" stroke="#00FF66" stroke-width="2.5" filter="url(#glow)"/>
  
  <!-- Plot Labels -->
  <text x="708" y="55" fill="#00FF66" font-family="monospace" font-size="11">CORE (ξ ≥ 1)</text>
  <text x="780" y="162" fill="#8B949E" font-family="monospace" font-size="10">DIFFUSE HALO</text>
  <text x="545" y="208" fill="#484F58" font-family="monospace" font-size="10">p*(x) · CORE–HALO COMPLEXITY MAXIMIZER</text>

  <!-- Left Typography -->
  <text x="40" y="48" fill="#00FF66" font-family="monospace" font-size="13" letter-spacing="1.5">● IISER KOLKATA // STATISTICAL &amp; MOLECULAR COMPLEXITY</text>
  <text x="40" y="96" fill="#F0F6FC" font-family="system-ui, -apple-system, sans-serif" font-weight="700" font-size="38">Akshat Sharma</text>
  <text x="40" y="130" fill="#8B949E" font-family="system-ui, -apple-system, sans-serif" font-size="16">BS–MS Researcher · Chemical &amp; Computational Sciences</text>
  
  <!-- Tagline Box -->
  <rect x="40" y="155" width="465" height="36" rx="6" fill="#161B22" stroke="#30363D"/>
  <text x="54" y="178" fill="#C9D1D9" font-family="monospace" font-size="12.5">"Information organizes matter. I build the math that explains why."</text>
</svg>
"""

with open("assets/hero.svg", "w") as f:
    f.write(hero_svg)

# 2. Generate divider.svg
divider_svg = """<svg width="900" height="24" viewBox="0 0 900 24" xmlns="http://w3.org">
  <line x1="0" y1="12" x2="410" y2="12" stroke="#21262D" stroke-width="1.5"/>
  <circle cx="435" cy="12" r="2.5" fill="#00FF66" opacity="0.6"/>
  <circle cx="450" cy="12" r="3.5" fill="#00FF66"/>
  <circle cx="465" cy="12" r="2.5" fill="#00FF66" opacity="0.6"/>
  <line x1="490" y1="12" x2="900" y2="12" stroke="#21262D" stroke-width="1.5"/>
</svg>
"""

with open("assets/divider.svg", "w") as f:
    f.write(divider_svg)

print("Generated assets/hero.svg and assets/divider.svg")
