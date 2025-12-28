import sys
from rembg import remove
from PIL import Image

# Check for correct usage
if len(sys.argv) < 3:
    print("Usage: uv run main.py <input_file> <output_file>")
    sys.exit(1)

input_path = sys.argv[1]
output_path = sys.argv[2]

print(f"Processing: {input_path}...")

try:
    # Open the image
    input_image = Image.open(input_path)

    # Remove the background
    output_image = remove(input_image)

    # Save the result
    output_image.save(output_path)
    print(f"✅ Done! Saved to: {output_path}")

except Exception as e:
    print(f"❌ Error: {e}")