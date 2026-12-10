import re

# Generate a high-resolution crisp SVG paper fiber texture
svg_content = """<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
  <defs>
    <!-- Rich purple linear and radial gradient -->
    <linearGradient id="purpleGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#411B68" />
      <stop offset="40%" stop-color="#321354" />
      <stop offset="80%" stop-color="#240B40" />
      <stop offset="100%" stop-color="#3A175E" />
    </linearGradient>

    <!-- Fine paper fiber noise filter -->
    <filter id="paperTexture" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="5" stitchTiles="stitch" result="noise" />
      <feColorMatrix type="matrix" values="
        0.2 0 0 0 0.15
        0 0.1 0 0 0.05
        0 0 0.3 0 0.25
        0 0 0 0.18 0" in="noise" result="coloredNoise" />
      <feComposite operator="in" in="coloredNoise" in2="SourceGraphic" result="compositeNoise" />
      <feBlend mode="overlay" in="compositeNoise" in2="SourceGraphic" />
    </filter>

    <radialGradient id="vignette" cx="50%" cy="50%" r="70%">
      <stop offset="60%" stop-color="#000000" stop-opacity="0" />
      <stop offset="100%" stop-color="#120424" stop-opacity="0.45" />
    </radialGradient>
  </defs>

  <!-- Base background rect -->
  <rect width="100%" height="100%" fill="url(#purpleGrad)" />

  <!-- Paper fiber texture overlay -->
  <rect width="100%" height="100%" fill="url(#purpleGrad)" filter="url(#paperTexture)" opacity="0.95" />

  <!-- Subtle vignette for cinematic depth -->
  <rect width="100%" height="100%" fill="url(#vignette)" />
</svg>
"""

with open('/Users/fari/.gemini/antigravity/scratch/website_dist/assets/uploads/fondo_textura_morada_hd.svg', 'w', encoding='utf-8') as f:
    f.write(svg_content)

print("Generated HD vector paper texture SVG!")
