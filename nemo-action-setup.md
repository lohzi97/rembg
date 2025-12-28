# How to Add a Python Script to Linux Mint Right-Click Menu

This guide explains how to add a custom option to the Linux Mint file manager (Nemo) context menu. Specifically, it covers running a Python script managed by `uv` to remove image backgrounds, auto-generating the output filename.

## Prerequisites

* Linux Mint (using the **Nemo** file manager).
* A working Python script (e.g., `main.py`).
* `uv` installed and configured.

---

## 1. Locate Your Script

You need the **absolute path** to the folder containing your `main.py`.
* **Example Path:** `/home/lohzi/path/to/your/project`
* **Script Name:** `main.py`

## 2. Create the Nemo Action File

Nemo stores context menu actions in `~/.local/share/nemo/actions/`.

1.  Open a terminal.
2.  Create/Edit the action file:
    ```bash
    xed ~/.local/share/nemo/actions/remove_bg.nemo_action
    ```
3.  Paste the configuration below into the file.

### Action Configuration Content

**Important:** Update the `cd` path in the `Exec` line to match your actual project folder.

```ini
[Nemo Action]
Name=Remove Background
Comment=Remove background using Python script with uv
Icon-Name=image-x-generic

# Logic:
# 1. Get full file path (%F)
# 2. Strip extension to get base filename
# 3. Change directory to script location (so uv finds the environment)
# 4. Run uv command with input path and new output filename (-bgrm.png)
Exec=bash -c 'full_path="%F"; filename="${full_path%.*}"; cd "/home/lohzi/path/to/your/project"; uv run main.py "$full_path" "${filename}-bgrm.png"'

# Configuration:
# Only show when exactly 1 file is selected
Selection=s
# Only show for specific image formats
Extensions=png;jpg;jpeg;webp;bmp;
# Escape spaces in filenames automatically
Quote=double

```

---

## 3. Apply Changes

For the new menu item to appear, you must restart the Nemo file manager.

1. Close all open folder windows.
2. Run the following command in your terminal:
```bash
nemo -q

```


3. Open "Pictures", right-click an image, and test the **Remove Background** option.

---

## Troubleshooting

### Nothing happens when clicking the button?

The environment inside the right-click menu might not know where `uv` is installed if it's not in the global system path.

**Solution:** Use the absolute path to `uv`.

1. Find your `uv` path:
```bash
which uv
# Output example: /home/lohzi/.cargo/bin/uv

```


2. Update the `Exec` line in the `.nemo_action` file:
```ini
Exec=bash -c '... cd "/path/to/project"; /home/lohzi/.cargo/bin/uv run main.py ...'

```



### Script runs but fails?

To debug, you can temporarily change the `Exec` command to keep a log file to see errors:

```ini
Exec=bash -c '... uv run main.py ... > /tmp/nemo-debug.log 2>&1'

```

Check the log with `cat /tmp/nemo-debug.log`.
