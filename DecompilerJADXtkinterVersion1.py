
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import re

BG = "#eeeeee"
PANEL = "#f5f5f5"
DARK = "#d8d8d8"
BORDER = "#999999"
TEXT = "#202020"
MUTED = "#777777"
SELECT = "#c5c5c5"


class JADXProject:
    def __init__(self, notebook, directory, console):
        self.directory = Path(directory)
        self.console = console
        self.frame = tk.Frame(notebook, bg=BG)
        self.file_paths = {}
        self.populated = set()

        self.build_ui()
        self.load_root()

    def log(self, message):
        self.console.configure(state="normal")
        self.console.insert("end", message + "\n")
        self.console.see("end")
        self.console.configure(state="disabled")

    def build_ui(self):
        self.frame.rowconfigure(0, weight=1)
        self.frame.columnconfigure(0, weight=1)

        main = tk.PanedWindow(
            self.frame,
            orient="horizontal",
            sashwidth=5,
            bg=BORDER,
            bd=0
        )
        main.grid(row=0, column=0, sticky="nsew")

        # PROJECT TREE
        left = tk.Frame(main, bg=PANEL, width=260)
        main.add(left, minsize=190)

        tk.Label(
            left,
            text="PROJECT TREE",
            bg=DARK,
            fg=TEXT,
            anchor="w",
            padx=8,
            pady=6,
            font=("Arial", 9, "bold")
        ).pack(fill="x")

        self.tree = ttk.Treeview(left, show="tree")
        self.tree.pack(fill="both", expand=True)

        self.tree.bind("<<TreeviewOpen>>", self.expand_directory)
        self.tree.bind("<Double-1>", self.open_file)

        # CLASS OUTLINE
        center = tk.Frame(main, bg=PANEL, width=250)
        main.add(center, minsize=180)

        tk.Label(
            center,
            text="CLASS OUTLINE",
            bg=DARK,
            fg=TEXT,
            anchor="w",
            padx=8,
            pady=6,
            font=("Arial", 9, "bold")
        ).pack(fill="x")

        self.outline = ttk.Treeview(center, show="tree")
        self.outline.pack(fill="both", expand=True)
        self.outline.bind("<Double-1>", self.goto_symbol)

        # SOURCE CODE
        right = tk.Frame(main, bg=PANEL)
        main.add(right, minsize=350)

        tk.Label(
            right,
            text="DECOMPILED SOURCE",
            bg=DARK,
            fg=TEXT,
            anchor="w",
            padx=8,
            pady=6,
            font=("Arial", 9, "bold")
        ).pack(fill="x")

        code_container = tk.Frame(right, bg=BG)
        code_container.pack(fill="both", expand=True)

        self.line_numbers = tk.Text(
            code_container,
            width=5,
            bg="#e2e2e2",
            fg=MUTED,
            font=("Consolas", 10),
            state="disabled",
            bd=0,
            padx=5,
            wrap="none"
        )
        self.line_numbers.pack(side="left", fill="y")

        self.code = tk.Text(
            code_container,
            bg="#ffffff",
            fg=TEXT,
            insertbackground=TEXT,
            selectbackground=SELECT,
            font=("Consolas", 10),
            wrap="none",
            undo=False,
            bd=0,
            padx=8,
            pady=5
        )
        self.code.pack(side="left", fill="both", expand=True)

        scrollbar_y = ttk.Scrollbar(
            code_container,
            orient="vertical",
            command=self.sync_scroll
        )
        scrollbar_y.pack(side="right", fill="y")

        scrollbar_x = ttk.Scrollbar(
            right,
            orient="horizontal",
            command=self.code.xview
        )
        scrollbar_x.pack(fill="x")

        self.code.configure(yscrollcommand=self.update_scroll)

        self.code.bind("<KeyRelease>", self.update_line_numbers)
        self.code.bind("<MouseWheel>", self.update_line_numbers)

        # SYNTAX COLORS
        self.code.tag_configure(
            "keyword",
            foreground="#d2691e",
            font=("Consolas", 10, "bold")
        )

        self.code.tag_configure(
            "string",
            foreground="#228b22"
        )

        self.code.tag_configure(
            "comment",
            foreground="#888888"
        )

        self.code.tag_configure(
            "number",
            foreground="#c0392b"
        )

        self.code.tag_configure(
            "class",
            foreground="#2874a6",
            font=("Consolas", 10, "bold")
        )

        self.code.tag_configure(
            "function",
            foreground="#884ea0"
        )

        self.code.tag_configure(
            "annotation",
            foreground="#795548"
        )

    def load_root(self):
        root_id = self.tree.insert(
            "",
            "end",
            text=self.directory.name or str(self.directory),
            open=True
        )

        self.file_paths[root_id] = self.directory
        self.insert_children(root_id, self.directory)

    def get_file_icon(self, path):
        icons = {
            ".java": "☕ ",
            ".kt": "🟣 ",
            ".xml": "📄 ",
            ".json": "📋 ",
            ".smali": "▤ ",
            ".txt": "📄 "
        }

        return icons.get(path.suffix.lower(), "📄 ")

    def insert_children(self, parent_id, directory):
        try:
            entries = sorted(
                directory.iterdir(),
                key=lambda p: (p.is_file(), p.name.lower())
            )

            for entry in entries:
                if entry.name.startswith("."):
                    continue

                if entry.is_dir():
                    item = self.tree.insert(
                        parent_id,
                        "end",
                        text="📁 " + entry.name
                    )

                    self.file_paths[item] = entry
                    self.tree.insert(item, "end", text="Loading...")

                elif entry.suffix.lower() in (
                    ".java", ".kt", ".xml",
                    ".json", ".smali", ".txt"
                ):
                    item = self.tree.insert(
                        parent_id,
                        "end",
                        text=self.get_file_icon(entry) + entry.name
                    )

                    self.file_paths[item] = entry

        except PermissionError:
            self.log(f"Permission denied: {directory}")

    def expand_directory(self, event=None):
        item = self.tree.focus()

        if item in self.populated:
            return

        path = self.file_paths.get(item)

        if not path or not path.is_dir():
            return

        self.tree.delete(*self.tree.get_children(item))
        self.insert_children(item, path)
        self.populated.add(item)

    def open_file(self, event=None):
        selected = self.tree.selection()

        if not selected:
            return

        path = self.file_paths.get(selected[0])

        if not path or not path.is_file():
            return

        try:
            content = path.read_text(
                encoding="utf-8",
                errors="replace"
            )

            self.code.delete("1.0", "end")
            self.code.insert("1.0", content)

            self.update_line_numbers()
            self.highlight_code(path.suffix.lower())
            self.update_outline(content)

            self.log(f"Opened: {path.name}")

        except OSError as error:
            messagebox.showerror("File Error", str(error))

    def highlight_code(self, extension):
        content = self.code.get("1.0", "end-1c")

        tags = (
            "keyword", "string", "comment",
            "number", "class", "function", "annotation"
        )

        for tag in tags:
            self.code.tag_remove(tag, "1.0", "end")

        if extension not in (".java", ".kt"):
            return

        patterns = {
            "comment": r"//.*?$|/\*[\s\S]*?\*/",
            "string": r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'',
            "annotation": r"@\w+",
            "keyword": (
                r"\b(public|private|protected|static|final|"
                r"abstract|class|interface|enum|extends|implements|"
                r"void|int|long|short|byte|float|double|boolean|"
                r"char|return|if|else|switch|case|break|continue|"
                r"for|while|do|new|this|super|import|package|"
                r"try|catch|finally|throw|throws|synchronized|"
                r"volatile|transient|native|instanceof|"
                r"fun|val|var|object|companion|override|"
                r"open|data|sealed|when|is|in|as|"
                r"lateinit|by|suspend|internal|"
                r"const|typealias|init)\b"
            ),
            "class": r"\b[A-Z][A-Za-z0-9_]*\b",
            "function": r"\b[A-Za-z_]\w*(?=\s*\()",
            "number": r"\b\d+(?:\.\d+)?\b"
        }

        # Apply comments and strings first.
        for tag in ("comment", "string"):
            for match in re.finditer(
                patterns[tag], content, re.MULTILINE
            ):
                self.code.tag_add(
                    tag,
                    f"1.0+{match.start()}c",
                    f"1.0+{match.end()}c"
                )

        # Apply remaining syntax tags.
        for tag in (
            "annotation", "keyword", "class",
            "function", "number"
        ):
            for match in re.finditer(
                patterns[tag], content, re.MULTILINE
            ):
                start = match.start()
                end = match.end()

                # Do not color inside comments or strings.
                index = self.code.index(f"1.0+{start}c")

                if self.code.tag_names(index):
                    existing = self.code.tag_names(index)

                    if "comment" in existing or "string" in existing:
                        continue

                self.code.tag_add(
                    tag,
                    f"1.0+{start}c",
                    f"1.0+{end}c"
                )

    def update_outline(self, content):
        self.outline.delete(*self.outline.get_children())

        patterns = [
            (r"\bclass\s+(\w+)", "Class"),
            (r"\binterface\s+(\w+)", "Interface"),
            (r"\benum\s+(\w+)", "Enum"),
            (r"\bfun\s+(\w+)\s*\(", "Function"),
            (r"\b(?:public|private|protected|static|final|\s)*\s+\w+\s+(\w+)\s*\([^;]*\)\s*\{", "Method")
        ]

        for line_number, line in enumerate(content.splitlines(), 1):
            for pattern, kind in patterns:
                match = re.search(pattern, line)

                if match:
                    self.outline.insert(
                        "",
                        "end",
                        text=f"{kind}: {match.group(1)}",
                        values=(line_number,)
                    )

    def goto_symbol(self, event=None):
        selected = self.outline.selection()

        if not selected:
            return

        line = self.outline.item(selected[0], "values")

        if line:
            self.code.see(f"{line[0]}.0")
            self.code.mark_set("insert", f"{line[0]}.0")
            self.code.focus_set()

    def update_line_numbers(self, event=None):
        self.line_numbers.configure(state="normal")
        self.line_numbers.delete("1.0", "end")

        total_lines = int(
            self.code.index("end-1c").split(".")[0]
        )

        numbers = "\n".join(
            str(number) for number in range(1, total_lines + 1)
        )

        self.line_numbers.insert("1.0", numbers)
        self.line_numbers.configure(state="disabled")

    def sync_scroll(self, *args):
        self.code.yview(*args)
        self.line_numbers.yview(*args)

    def update_scroll(self, *args):
        self.line_numbers.yview_moveto(args[0])
        self.code.yview_moveto(args[0])


class JADXExplorer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("apkPulse - CodeBrowser")
        self.root.geometry("1350x850")
        self.root.minsize(900, 600)
        self.root.configure(bg=BG)

        self.projects = []

        self.configure_style()
        self.build_menu()
        self.build_toolbar()
        self.build_workspace()
        self.build_console()
        self.build_status()

    def configure_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TNotebook",
            background=BG,
            borderwidth=0
        )

        style.configure(
            "TNotebook.Tab",
            background=DARK,
            foreground=TEXT,
            padding=(12, 5)
        )

        style.map(
            "TNotebook.Tab",
            background=[("selected", "#ffffff")],
            foreground=[("selected", TEXT)]
        )

        style.configure(
            "Treeview",
            background="#ffffff",
            foreground=TEXT,
            fieldbackground="#ffffff",
            rowheight=23,
            borderwidth=0,
            font=("Arial", 9)
        )

        style.map(
            "Treeview",
            background=[("selected", SELECT)],
            foreground=[("selected", TEXT)]
        )

    def build_menu(self):
        menu = tk.Menu(
            self.root,
            bg=BG,
            fg=TEXT,
            activebackground=SELECT
        )

        file_menu = tk.Menu(menu, tearoff=0)

        file_menu.add_command(
            label="Open Decompiled Project",
            command=self.select_directory
        )

        file_menu.add_separator()

        file_menu.add_command(
            label="Exit",
            command=self.root.destroy
        )

        menu.add_cascade(label="File", menu=file_menu)
        self.root.config(menu=menu)

    def build_toolbar(self):
        toolbar = tk.Frame(
            self.root,
            bg=DARK,
            height=36
        )
        toolbar.pack(fill="x")

        tk.Label(
            toolbar,
            text="apkPulse | JADX CodeBrowser",
            bg=DARK,
            fg=TEXT,
            font=("Arial", 10, "bold")
        ).pack(side="left", padx=10, pady=5)

    def build_workspace(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=3
        )

    def build_console(self):
        console_frame = tk.Frame(self.root, bg=PANEL)
        console_frame.pack(fill="x", padx=5, pady=2)

        tk.Label(
            console_frame,
            text="CONSOLE",
            bg=DARK,
            fg=TEXT,
            anchor="w",
            padx=8
        ).pack(fill="x")

        self.console = tk.Text(
            console_frame,
            height=6,
            bg="#ffffff",
            fg=TEXT,
            font=("Consolas", 9),
            bd=0,
            state="disabled"
        )
        self.console.pack(fill="x")

    def build_status(self):
        self.status = tk.Label(
            self.root,
            text="Ready",
            bg=DARK,
            fg=TEXT,
            anchor="w",
            padx=8
        )
        self.status.pack(fill="x", side="bottom")

    def select_directory(self):
        directory = filedialog.askdirectory(
            title="Select JADX Decompiled Project",
            initialdir=str(Path.home() / "Downloads")
        )

        if not directory:
            return

        selected = Path(directory)

        if selected.name.lower() == "sources":
            source_directory = selected

        elif (selected / "sources").is_dir():
            source_directory = selected / "sources"

        else:
            has_sources = any(selected.rglob("*.java")) or any(
                selected.rglob("*.kt")
            )

            if not has_sources:
                messagebox.showerror(
                    "Invalid Directory",
                    "No JADX source files found."
                )
                return

            source_directory = selected

        project = JADXProject(
            self.notebook,
            source_directory,
            self.console
        )

        self.projects.append(project)

        self.notebook.add(
            project.frame,
            text=selected.name
        )

        self.notebook.select(project.frame)

        self.status.configure(
            text=f"Project: {source_directory}"
        )

    def run(self):
        self.root.mainloop()


def JADXanalysis():
    app = JADXExplorer()
    app.run()


if __name__ == "__main__":
    JADXanalysis()
