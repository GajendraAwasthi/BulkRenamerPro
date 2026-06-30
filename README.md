# 🗂️ BulkRenamerPro

A simple, no-frills desktop GUI tool that bulk-renames every file (or folder) inside a chosen directory using **any custom name you type in**, with sequential numbers applied in the proper order — live preview, undo support, zero dependencies.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)
![License](https://img.shields.io/badge/License-Free%20%28Credit%20Required%29-yellow)

---

## 📌 About

Got a folder full of files with messy or inconsistent names — vacation photos, lecture videos, invoices, project assets? **BulkRenamerPro** lets you pick a folder, type any name you want (e.g. `Vacation`, `Track`, `Invoice`), and it renames every file in sequence: `Vacation 1`, `Vacation 2`, `Vacation 3`...

No command line knowledge needed — everything is controlled through a clean GUI, with a live preview so you always see exactly what will happen *before* any file is touched.

---

## ✨ Features

- ✅ Rename files using **any custom name** you choose — not a fixed template
- ✅ Live preview table updates instantly as you adjust settings
- ✅ One-click **Undo** to fully revert the last rename operation, even after closing the app
- ✅ Built entirely with Python's standard library — no installs, no internet required

---

## 🖼️ Screenshot

> _Add a screenshot or GIF of the app here to help users see it in action._
>
> ```markdown
> ![BulkRenamerPro Screenshot](screenshot.png)
> ```

---

## ⚙️ Adjustable Options

BulkRenamerPro gives you fine control over exactly how files get renamed:

| Option | What it does |
|---|---|
| **Start number** | The number the sequence begins at (e.g. start at `1`, or `100` if continuing a series) |
| **Step** | How much the number increases each time (e.g. step `2` → 1, 3, 5, 7...) |
| **Zero-pad width** | Pads numbers with leading zeros for clean sorting (e.g. width `3` → `001`, `002`, `003`) |
| **Order by** | Determines the "proper order" files are numbered in — choose `Name`, `Date created`, `Date modified`, or `Size` |
| **Reverse order** | Flips whichever sort order you picked, newest-first or largest-first instead of the default |
| **Extension filter** | Only renames files matching a specific extension (e.g. `mp4` to skip everything else in a mixed folder) |
| **Include subfolders** | When enabled, folders inside the target directory get renamed too, not just files |
| **Keep file extension** | Keeps the original extension (`.jpg`, `.pdf`, etc.) attached to the new name automatically |

These options combine — for example, you could rename only `.png` files, sorted by date modified, starting at `10`, padded to 3 digits, to get `Photo 010`, `Photo 011`, `Photo 012`...

---

## 🧰 Requirements

- Python 3.9 or higher
- Tkinter (GUI library)
  - ✅ Included by default with Python on **Windows** and **macOS**
  - 🐧 On **Linux**, install it separately:

    ```bash
    sudo apt install python3-tk
    ```

No third-party packages or `pip install` steps required.

---

## 🚀 How to Use

1. Clone or download this repository:

   ```bash
   git clone https://github.com/GajendraAwasthi/BulkRenamerPro.git
   cd BulkRenamerPro
   ```

2. Run the script:

   ```bash
   python BulkRenamerPro.py
   ```

3. Click **Browse** and select the folder you want to rename files in.
4. Type your desired name into the **New name** field.
5. Adjust options as needed:
   - Start number, step, zero-pad width
   - Order by (Name / Date created / Date modified / Size)
   - Extension filter, include subfolders, keep extension
6. Review the live preview table to confirm everything looks right.
7. Click **Rename All** and confirm the prompt.
8. Made a mistake? Click **Undo Last Rename** to instantly restore the original file names.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the project
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

Feel free to also check the [issues page](https://github.com/GajendraAwasthi/BulkRenamerPro/issues) if you want to contribute.

---

## 📄 License

This project is **free to use, modify, and share** — for personal or commercial purposes — **on the condition that credit is given to the original author.**

If you use, fork, or redistribute this project, please retain the credit below:

> Originally created by **Gajendra Awasthi** ([@GajendraAwasthi](https://github.com/GajendraAwasthi))

---

## 🙋 Author

**Gajendra Awasthi**
GitHub: [@GajendraAwasthi](https://github.com/GajendraAwasthi)
Repository: [BulkRenamerPro](https://github.com/GajendraAwasthi/BulkRenamerPro)

---

⭐ If you find this project useful, consider giving it a star on GitHub!
