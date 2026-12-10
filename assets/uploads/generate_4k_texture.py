import numpy as np
from PIL import Image, ImageFilter, ImageEnhance

# 1. Dimensions for 4K UHD
width, height = 3840, 2160

# 2. Create base gradient matrix
x = np.linspace(0, 1, width)
y = np.linspace(0, 1, height)
xx, yy = np.meshgrid(x, y)

# Color stops in RGB
# Top-left: #481F78 (72, 31, 120)
# Center: #321354 (50, 19, 84)
# Bottom-right: #220A3D (34, 10, 61)

r = (72 * (1 - xx) * (1 - yy) + 50 * xx * (1 - yy) + 34 * xx * yy + 50 * (1 - xx) * yy)
g = (31 * (1 - xx) * (1 - yy) + 19 * xx * (1 - yy) + 10 * xx * yy + 19 * (1 - xx) * yy)
b = (120 * (1 - xx) * (1 - yy) + 84 * xx * (1 - yy) + 61 * xx * yy + 84 * (1 - xx) * yy)

# 3. Add high-frequency organic paper fiber noise
np.random.seed(42)
paper_noise = np.random.normal(0, 12, (height, width))
fiber_noise = np.random.uniform(-18, 18, (height, width))

# Fine fiber streaks
r = np.clip(r + paper_noise + fiber_noise * 0.5, 0, 255).astype(np.uint8)
g = np.clip(g + paper_noise * 0.7 + fiber_noise * 0.3, 0, 255).astype(np.uint8)
b = np.clip(b + paper_noise + fiber_noise * 0.6, 0, 255).astype(np.uint8)

# Stack channels
rgb = np.dstack((r, g, b))
img = Image.fromarray(rgb, 'RGB')

# 4. Apply subtle paper texture blur and sharpening
img = img.filter(ImageFilter.SMOOTH_MORE)
img = img.filter(ImageFilter.UnsharpMask(radius=2, percent=150, threshold=3))

# Enhance contrast slightly
enhancer = ImageEnhance.Contrast(img)
img = enhancer.enhance(1.12)

# Save as high-quality 4K JPEG (quality=95)
img.save('/Users/fari/.gemini/antigravity/scratch/website_dist/assets/uploads/fondo_textura_morada_4k.jpg', 'JPEG', quality=95)
print("Saved 4K UHD texture image successfully! (3840x2160)")
