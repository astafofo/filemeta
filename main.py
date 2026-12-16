"""Inspect basic file metadata in a small Tkinter desktop window."""

import json
import mimetypes
import os
import stat
import tkinter as tk
from datetime import datetime
from tkinter import filedialog, messagebox, ttk


def describe(path):
    info = os.stat(path)
    return {
        "path": os.path.abspath(path),
        "name": os.path.basename(path),
        "extension": os.path.splitext(path)[1] or "(none)",
        "size_bytes": info.st_size,
        "size_human": format_size(info.st_size),
        "mime_type": mimetypes.guess_type(path)[0] or "unknown",
        "is_file": stat.S_ISREG(info.st_mode),
        "is_directory": stat.S_ISDIR(info.st_mode),
        "readable": os.access(path, os.R_OK),
        "writable": os.access(path, os.W_OK),
        "created_or_changed_local": datetime.fromtimestamp(
            getattr(info, "st_birthtime", info.st_ctime)
        ).astimezone().isoformat(),
        "modified_local": datetime.fromtimestamp(info.st_mtime).astimezone().isoformat(),
        "accessed_local": datetime.fromtimestamp(info.st_atime).astimezone().isoformat(),
    }


def format_size(size):
    value = float(size)
    for unit in ("B", "KiB", "MiB", "GiB", "TiB"):
        if value < 1024 or unit == "TiB":
            return f"{value:.2f} {unit}" if unit != "B" else f"{size} B"
        value /= 1024


class FileMetaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("filemeta — File details")
        self.root.geometry("680x520")
        self.root.minsize(480, 400)
        self.data = None

        style = ttk.Style()
        style.configure("Title.TLabel", font=("Segoe UI", 19, "bold"))
        style.configure("Muted.TLabel", foreground="#61706a")
        style.configure("Value.TLabel", font=("Consolas", 10))
        container = ttk.Frame(root, padding=24)
        container.pack(fill="both", expand=True)
        ttk.Label(container, text="File details", style="Title.TLabel").pack(anchor="w")
        ttk.Label(container, text="Inspect metadata locally. No file contents are opened.",
                  style="Muted.TLabel").pack(anchor="w", pady=(5, 18))
        actions = ttk.Frame(container)
        actions.pack(fill="x", pady=(0, 14))
        ttk.Button(actions, text="Choose file or folder…", command=self.choose).pack(side="left")
        self.export_button = ttk.Button(actions, text="Export JSON…", command=self.export, state="disabled")
        self.export_button.pack(side="right")
        self.path_label = ttk.Label(container, text="No item selected", style="Muted.TLabel", wraplength=620)
        self.path_label.pack(anchor="w", pady=(0, 12))
        self.details = ttk.Treeview(container, columns=("value",), show="tree headings", height=12)
        self.details.heading("#0", text="Property")
        self.details.heading("value", text="Value")
        self.details.column("#0", width=170, stretch=False)
        self.details.column("value", width=430)
        self.details.pack(fill="both", expand=True)
        self.details.tag_configure("odd", background="#f2f5f3")

    def choose(self):
        path = filedialog.askopenfilename(title="Select a file")
        if not path:
            path = filedialog.askdirectory(title="Or select a folder")
        if not path:
            return
        try:
            self.data = describe(path)
        except OSError as error:
            messagebox.showerror("Could not inspect item", str(error), parent=self.root)
            return
        self.path_label.configure(text=self.data["path"])
        self.details.delete(*self.details.get_children())
        labels = {
            "name": "Name", "extension": "Extension", "size_human": "Size",
            "size_bytes": "Size (bytes)", "mime_type": "MIME type",
            "is_file": "Regular file", "is_directory": "Directory",
            "readable": "Readable", "writable": "Writable",
            "created_or_changed_local": "Created / changed (local)", "modified_local": "Modified (local)",
            "accessed_local": "Accessed (local)",
        }
        for index, (key, label) in enumerate(labels.items()):
            self.details.insert("", "end", text=label, values=(str(self.data[key]),),
                                tags=("odd",) if index % 2 else ())
        self.export_button.configure(state="normal")

    def export(self):
        if self.data is None:
            return
        path = filedialog.asksaveasfilename(
            title="Export metadata", defaultextension=".json",
            filetypes=[("JSON file", "*.json"), ("All files", "*.*")]
        )
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as output:
                json.dump(self.data, output, indent=2, ensure_ascii=False)
                output.write("\n")
        except OSError as error:
            messagebox.showerror("Could not export metadata", str(error), parent=self.root)
            return
        messagebox.showinfo("Export complete", f"Metadata saved to:\n{path}", parent=self.root)


def main():
    root = tk.Tk()
    FileMetaApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
