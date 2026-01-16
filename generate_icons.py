"""
Generate extension icons from base image
"""
from PIL import Image
import os

# Source image path
source_path = r"C:\Users\anish\.gemini\antigravity\brain\d90dac17-09ee-459a-862b-309016a5f22f\extension_icon_1768589184370.png"

# Output directory
output_dir = "extension/icons"
os.makedirs(output_dir, exist_ok=True)

# Icon sizes
sizes = [16, 48, 128]

# Open source image
img = Image.open(source_path)

# Generate icons
for size in sizes:
    resized = img.resize((size, size), Image.Resampling.LANCZOS)
    output_path = os.path.join(output_dir, f"icon{size}.png")
    resized.save(output_path, "PNG")
    print(f"✅ Created {output_path}")

print("\n🎉 Extension icons generated successfully!")
