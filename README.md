# AI Background Remover (Python + uv)

A simple, local Python script to remove image backgrounds using `rembg` and `uv`.
This setup is optimized for Linux Mint and uses the CPU (stable) to avoid NVIDIA driver conflicts.

## 1. Prerequisites
You need **uv** installed (the modern Python package manager).
If you don't have it yet:
```bash
curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh

```

*(Restart your terminal after installing).*

## 2. Installation (First Time Setup)

Run these commands to set up the isolated environment and install dependencies.
We explicitly use **Python 3.11** and force a newer **Numba** version to prevent installation crashes.

```bash
# 1. Create directory (if you haven't already)
mkdir bg-remover
cd bg-remover

# 2. Initialize project with Python 3.11
uv init --python 3.11

# 3. Install dependencies
# We lock numba>=0.59.0 to avoid "llvmlite" errors on newer systems
uv add rembg pillow onnxruntime "numba>=0.59.0"

```

## 3. The Script (`main.py`)

Ensure your `main.py` contains the following code:

```python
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

```

## 4. Usage

You do not need to activate any virtual environments. Just run:

```bash
uv run main.py path/to/image.jpg path/to/output.png

```

### Examples

```bash
# Relative path
uv run main.py photo.jpg result.png

# Absolute path
uv run main.py /home/user/Pictures/me.jpg /home/user/Desktop/me_nobg.png

```

## 5. Troubleshooting / Notes

* **First Run Delay:** The first time you process an image, `rembg` will download the U2Net AI model (~100MB). This is normal; subsequent runs will be instant.
* **Python Version:** This project is locked to Python 3.11. Do not use 3.14 (too new) or 3.9 (too old for future updates).
* **GPU vs CPU:** This setup uses `onnxruntime` (CPU).
* *Why?* It is fast enough (2-4s per image) and avoids "Dependency Hell" with NVIDIA drivers on Linux.
* If you really need GPU, you must install `onnxruntime-gpu` and ensure your CUDA drivers match exactly.
