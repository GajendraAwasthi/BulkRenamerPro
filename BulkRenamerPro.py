#!/usr/bin/env python3
"""
Bulk Renamer Pro - GUI Edition
================================
A desktop GUI tool to bulk-rename every file (or folder) inside a chosen
directory, using ANY custom name the user types in, with sequential numbers
applied in proper order.

Run:
    python bulk_renamer_gui.py

Requires: Python 3.9+ with Tkinter (included in standard Python installs on
Windows/Mac; on Linux: sudo apt install python3-tk)
"""

import json
import os
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

LOG_FILENAME = ".bulk_renamer_log.json"


class BulkRenamerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Bulk Renamer Pro")
        self.geometry("880x620")
        self.minsize(780, 560)
        self.configure(bg="#1e1e2e")

        self.folder_path = tk.StringVar()
        self.base_name = tk.StringVar(value="File")
        self.start_num = tk.IntVar(value=1)
        self.step_num = tk.IntVar(value=1)
        self.pad_width = tk.IntVar(value=0)
        self.sort_by = tk.StringVar(value="Name")
        self.reverse_order = tk.BooleanVar(value=False)
        self.include_dirs = tk.BooleanVar(value=False)
        self.keep_ext = tk.BooleanVar(value=True)
        self.ext_filter = tk.StringVar(value="")
        self.separator = tk.StringVar(value=" ")

        self.items = []          # Path objects in current order
        self.preview_pairs = []  # (original_path, new_name)

        self._build_ui()

    # ---------------------------------------------------------- UI BUILD
    def _build_ui(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background="#1e1e2e")
        style.configure("TLabel", background="#1e1e2e", foreground="#cdd6f4", font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 16, "bold"), foreground="#89b4fa")
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
        style.configure("TEntry", padding=4)
        style.configure("TCheckbutton", background="#1e1e2e", foreground="#cdd6f4")
        style.configure("Treeview", background="#313244", fieldbackground="#313244",
                         foreground="#cdd6f4", rowheight=24)
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))

        root = ttk.Frame(self, padding=14)
        root.pack(fill="both", expand=True)

        ttk.Label(root, text="Bulk Renamer Pro", style="Header.TLabel").pack(anchor="w")
        ttk.Label(root, text="Pick a folder, type any name you want, and renumber everything in order.").pack(
            anchor="w", pady=(0, 12))

        # --- Folder picker row ---
        folder_row = ttk.Frame(root)
        folder_row.pack(fill="x", pady=4)
        ttk.Label(folder_row, text="Folder:", width=12).pack(side="left")
        ttk.Entry(folder_row, textvariable=self.folder_path).pack(side="left", fill="x", expand=True, padx=6)
        ttk.Button(folder_row, text="Browse...", command=self.browse_folder).pack(side="left")

        # --- Name pattern row ---
        name_row = ttk.Frame(root)
        name_row.pack(fill="x", pady=4)
        ttk.Label(name_row, text="New name:", width=12).pack(side="left")
        entry = ttk.Entry(name_row, textvariable=self.base_name)
        entry.pack(side="left", fill="x", expand=True, padx=6)
        ttk.Label(name_row, text="(numbers added automatically)").pack(side="left")

        # --- Options grid ---
        opts = ttk.Frame(root)
        opts.pack(fill="x", pady=10)

        def labeled(parent, text, widget, col, row):
            ttk.Label(parent, text=text).grid(row=row, column=col * 2, sticky="w", padx=(0, 6), pady=4)
            widget.grid(row=row, column=col * 2 + 1, sticky="w", padx=(0, 24), pady=4)

        labeled(opts, "Start at:", ttk.Spinbox(opts, from_=0, to=999999, textvariable=self.start_num, width=8), 0, 0)
        labeled(opts, "Step:", ttk.Spinbox(opts, from_=1, to=1000, textvariable=self.step_num, width=8), 1, 0)
        labeled(opts, "Zero-pad width:", ttk.Spinbox(opts, from_=0, to=10, textvariable=self.pad_width, width=8), 2, 0)

        sort_combo = ttk.Combobox(opts, textvariable=self.sort_by, width=10, state="readonly",
                                   values=["Name", "Date created", "Date modified", "Size"])
        labeled(opts, "Order by:", sort_combo, 0, 1)
        labeled(opts, "Separator:", ttk.Entry(opts, textvariable=self.separator, width=8), 1, 1)
        labeled(opts, "Only extension:", ttk.Entry(opts, textvariable=self.ext_filter, width=10), 2, 1)

        check_row = ttk.Frame(root)
        check_row.pack(fill="x", pady=(0, 10))
        ttk.Checkbutton(check_row, text="Reverse order", variable=self.reverse_order,
                         command=self.refresh_preview).pack(side="left", padx=(0, 16))
        ttk.Checkbutton(check_row, text="Include subfolders too", variable=self.include_dirs,
                         command=self.refresh_preview).pack(side="left", padx=(0, 16))
        ttk.Checkbutton(check_row, text="Keep file extension", variable=self.keep_ext,
                         command=self.refresh_preview).pack(side="left")

        # --- Preview table ---
        table_frame = ttk.Frame(root)
        table_frame.pack(fill="both", expand=True, pady=(0, 10))

        columns = ("old", "new")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="none")
        self.tree.heading("old", text="Current name")
        self.tree.heading("new", text="New name")
        self.tree.column("old", width=380)
        self.tree.column("new", width=380)
        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        # --- Action buttons ---
        action_row = ttk.Frame(root)
        action_row.pack(fill="x")
        ttk.Button(action_row, text="Preview", command=self.refresh_preview).pack(side="left")
        self.rename_btn = ttk.Button(action_row, text="Rename All", command=self.do_rename)
        self.rename_btn.pack(side="left", padx=8)
        ttk.Button(action_row, text="Undo Last Rename", command=self.do_undo).pack(side="left")

        self.status_label = ttk.Label(root, text="Pick a folder to begin.")
        self.status_label.pack(anchor="w", pady=(8, 0))

        # auto-refresh preview on key release for live feedback
        for var in (self.base_name, self.start_num, self.step_num, self.pad_width,
                    self.sort_by, self.ext_filter, self.separator):
            var.trace_add("write", lambda *_: self.refresh_preview())

    # ---------------------------------------------------------- LOGIC
    def browse_folder(self):
        path = filedialog.askdirectory(title="Choose a folder to rename files in")
        if path:
            self.folder_path.set(path)
            self.refresh_preview()

    def _get_items(self, folder: Path):
        items = []
        ext = self.ext_filter.get().strip().lstrip(".")
        for entry in folder.iterdir():
            if entry.name == LOG_FILENAME:
                continue
            if entry.is_dir() and not self.include_dirs.get():
                continue
            if ext and entry.is_file() and entry.suffix.lower().lstrip(".") != ext.lower():
                continue
            items.append(entry)

        sort_key = self.sort_by.get()
        if sort_key == "Name":
            items.sort(key=lambda p: p.name.lower())
        elif sort_key == "Date created":
            items.sort(key=lambda p: p.stat().st_ctime)
        elif sort_key == "Date modified":
            items.sort(key=lambda p: p.stat().st_mtime)
        elif sort_key == "Size":
            items.sort(key=lambda p: p.stat().st_size)
        if self.reverse_order.get():
            items.reverse()
        return items

    def _build_new_name(self, original: Path, n: int) -> str:
        pad = self.pad_width.get()
        number_str = str(n).zfill(pad) if pad else str(n)
        base = self.base_name.get().strip() or "File"
        sep = self.separator.get()
        name = f"{base}{sep}{number_str}"
        if self.keep_ext.get() and original.is_file():
            name += original.suffix
        return name

    def refresh_preview(self):
        folder_str = self.folder_path.get().strip()
        for row in self.tree.get_children():
            self.tree.delete(row)
        self.preview_pairs = []

        if not folder_str:
            self.status_label.config(text="Pick a folder to begin.")
            return
        folder = Path(folder_str)
        if not folder.exists() or not folder.is_dir():
            self.status_label.config(text="That folder doesn't exist.")
            return

        try:
            items = self._get_items(folder)
        except Exception as e:
            self.status_label.config(text=f"Error reading folder: {e}")
            return

        n = self.start_num.get()
        step = self.step_num.get() or 1
        used_names = set()
        for original in items:
            new_name = self._build_new_name(original, n)
            # avoid duplicate preview names by appending (k)
            final_name = new_name
            k = 1
            while final_name in used_names:
                stem = Path(new_name).stem
                suffix = Path(new_name).suffix
                final_name = f"{stem} ({k}){suffix}"
                k += 1
            used_names.add(final_name)

            self.preview_pairs.append((original, final_name))
            self.tree.insert("", "end", values=(original.name, final_name))
            n += step

        self.status_label.config(text=f"{len(items)} item(s) ready. Review the preview, then click Rename All.")

    def do_rename(self):
        if not self.preview_pairs:
            messagebox.showinfo("Nothing to rename", "No files found to rename. Pick a folder first.")
            return

        folder = Path(self.folder_path.get())
        confirm = messagebox.askyesno(
            "Confirm rename",
            f"Rename {len(self.preview_pairs)} item(s) in:\n{folder}\n\nThis can be undone afterward."
        )
        if not confirm:
            return

        mapping = []
        errors = []
        for original, new_name in self.preview_pairs:
            target = folder / new_name
            try:
                # resolve collisions with existing untouched files
                final_target = target
                k = 1
                while final_target.exists() and final_target != original:
                    final_target = folder / f"{target.stem} ({k}){target.suffix}"
                    k += 1
                original.rename(final_target)
                mapping.append([original.name, final_target.name])
            except Exception as e:
                errors.append(f"{original.name}: {e}")

        if mapping:
            self._save_log(folder, mapping)

        msg = f"Renamed {len(mapping)} item(s)."
        if errors:
            msg += f"\n\n{len(errors)} error(s):\n" + "\n".join(errors[:10])
        messagebox.showinfo("Done", msg)
        self.refresh_preview()

    def _save_log(self, folder: Path, mapping):
        data = {"timestamp": datetime.now().isoformat(), "mapping": mapping}
        with open(folder / LOG_FILENAME, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def do_undo(self):
        folder_str = self.folder_path.get().strip()
        if not folder_str:
            messagebox.showinfo("Pick a folder", "Choose the folder you renamed first.")
            return
        folder = Path(folder_str)
        log_path = folder / LOG_FILENAME
        if not log_path.exists():
            messagebox.showinfo("Nothing to undo", "No rename history found in this folder.")
            return

        with open(log_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        mapping = data.get("mapping", [])

        restored, skipped = 0, 0
        for old_name, new_name in reversed(mapping):
            new_path = folder / new_name
            old_path = folder / old_name
            if not new_path.exists() or old_path.exists():
                skipped += 1
                continue
            new_path.rename(old_path)
            restored += 1

        log_path.unlink(missing_ok=True)
        messagebox.showinfo("Undo complete", f"Restored {restored} item(s). Skipped {skipped}.")
        self.refresh_preview()


if __name__ == "__main__":
    app = BulkRenamerApp()
    app.mainloop()
