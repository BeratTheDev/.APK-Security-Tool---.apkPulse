import tkinter as tk
import customtkinter as ctk
from tkinter import ttk
from tkinter import filedialog, messagebox
from pathlib import Path
import re


BG = "#121212"
SIDEBAR_BG = "#1C1C1C"
EDITOR_BG = "#121212"

COLORS = {
    "keyword": "#C792EA",
    "string": "#C3E88D",
    "comment": "#676E95",
    "annotation": "#FFCB6B",
    "number": "#F78C6C",
    "type": "#82AAFF",
}


def select_directory(notebook, close_sidebar):

    directory = filedialog.askdirectory(
        title="Select JADX Output Folder"
    )

    if not directory:
        return

    source_path = Path(directory) / "sources"

    if not source_path.is_dir():
        messagebox.showerror(
            "Error",
            "Sources folder not found!"
        )
        return

    # CREATE TAB

    tab = tk.Frame(
        notebook,
        bg=BG
    )

    notebook.add(
        tab,
        text=Path(directory).name
    )

    notebook.select(tab)

    # CLOSE SIDEBAR

    close_sidebar()

    # MAIN LAYOUT

    main_frame = tk.Frame(
        tab,
        bg=BG
    )

    main_frame.pack(
        fill="both",
        expand=True
    )

    # EXPLORER

    explorer_frame = tk.Frame(
        main_frame,
        bg=BG,
        width=350
    )

    explorer_frame.pack(
        side="left",
        fill="y"
    )

    explorer_frame.pack_propagate(False)

    explorer = ttk.Treeview(
        explorer_frame,
        show="tree"
    )

    explorer.pack(
        side="left",
        fill="both",
        expand=True
    )

    explorer_scrollbar = ttk.Scrollbar(
        explorer_frame,
        orient="vertical",
        command=explorer.yview
    )

    explorer_scrollbar.pack(
        side="right",
        fill="y"
    )

    explorer.configure(
        yscrollcommand=explorer_scrollbar.set
    )

    # EDITOR

    editor_frame = tk.Frame(
        main_frame,
        bg=BG
    )

    editor_frame.pack(
        side="right",
        fill="both",
        expand=True
    )

    file_label = tk.Label(
        editor_frame,
        text="Select a Java file",
        bg=BG,
        fg="#AAAAAA",
        anchor="w",
        padx=10
    )

    file_label.pack(
        fill="x",
        pady=5
    )

    code_frame = tk.Frame(
        editor_frame,
        bg=EDITOR_BG
    )

    code_frame.pack(
        fill="both",
        expand=True
    )

    code_editor = tk.Text(
        code_frame,
        bg=EDITOR_BG,
        fg="#D4D4D4",
        insertbackground="white",
        selectbackground="#303030",
        font=("Consolas", 11),
        wrap="none",
        borderwidth=0,
        padx=10,
        pady=10,
        undo=False
    )

    code_editor.pack(
        side="left",
        fill="both",
        expand=True
    )

    # SCROLLBARS

    vertical_scrollbar = ttk.Scrollbar(
        code_frame,
        orient="vertical",
        command=code_editor.yview
    )

    vertical_scrollbar.pack(
        side="right",
        fill="y"
    )

    horizontal_scrollbar = ttk.Scrollbar(
        editor_frame,
        orient="horizontal",
        command=code_editor.xview
    )

    horizontal_scrollbar.pack(
        side="bottom",
        fill="x"
    )

    code_editor.configure(
        yscrollcommand=vertical_scrollbar.set,
        xscrollcommand=horizontal_scrollbar.set
    )

    code_editor.configure(state="disabled")

    # SYNTAX HIGHLIGHTING

    code_editor.tag_configure(
        "keyword",
        foreground=COLORS["keyword"]
    )

    code_editor.tag_configure(
        "string",
        foreground=COLORS["string"]
    )

    code_editor.tag_configure(
        "comment",
        foreground=COLORS["comment"]
    )

    code_editor.tag_configure(
        "annotation",
        foreground=COLORS["annotation"]
    )

    code_editor.tag_configure(
        "number",
        foreground=COLORS["number"]
    )

    code_editor.tag_configure(
        "type",
        foreground=COLORS["type"]
    )

    keywords = (
        r"\b(?:public|private|protected|static|final|"
        r"void|class|interface|enum|extends|implements|"
        r"return|new|if|else|for|while|do|switch|case|"
        r"break|continue|try|catch|finally|throw|throws|"
        r"import|package|this|super|abstract|synchronized|"
        r"volatile|transient|native|instanceof|"
        r"true|false|null)\b"
    )

    types = (
        r"\b(?:int|long|short|byte|float|double|char|"
        r"boolean|String|Object|Integer|Boolean|"
        r"List|ArrayList|Map|HashMap|Set|void)\b"
    )

    patterns = [
        ("comment", r"//[^\n]*|/\*[\s\S]*?\*/"),
        ("string", r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\''),
        ("annotation", r"@\w+"),
        ("keyword", keywords),
        ("type", types),
        ("number", r"\b\d+(?:\.\d+)?\b"),
    ]

    def highlight_code():

        code_editor.tag_remove(
            "keyword", "1.0", "end"
        )

        for tag in COLORS:
            code_editor.tag_remove(
                tag,
                "1.0",
                "end"
            )

        content = code_editor.get(
            "1.0",
            "end-1c"
        )

        # Match tokens while ignoring keywords inside
        # comments and strings.

        combined_pattern = re.compile(
            "|".join(
                f"(?P<{name}>{pattern})"
                for name, pattern in patterns
            )
        )

        for match in combined_pattern.finditer(content):

            tag = match.lastgroup

            start = f"1.0+{match.start()}c"
            end = f"1.0+{match.end()}c"

            code_editor.tag_add(
                tag,
                start,
                end
            )

    # FILE PATH STORAGE

    file_paths = {}

    # OPEN JAVA FILE

    def open_file(event):

        selected_item = explorer.selection()

        if not selected_item:
            return

        item_id = selected_item[0]

        if item_id not in file_paths:
            return

        file_path = file_paths[item_id]

        if not file_path.is_file():
            return

        if file_path.suffix.lower() != ".java":
            return

        try:

            content = file_path.read_text(
                encoding="utf-8",
                errors="replace"
            )

            code_editor.configure(
                state="normal"
            )

            code_editor.delete(
                "1.0",
                "end"
            )

            code_editor.insert(
                "1.0",
                content
            )

            highlight_code()

            code_editor.configure(
                state="disabled"
            )

            file_label.configure(
                text=str(file_path)
            )

        except OSError as error:

            messagebox.showerror(
                "File Error",
                str(error)
            )

    explorer.bind(
        "<<TreeviewSelect>>",
        open_file
    )

    # BUILD EXPLORER

    root_node = explorer.insert(
        "",
        "end",
        text="📁 sources",
        open=True
    )

    file_paths[root_node] = source_path

    def add_directory(parent, path):

        try:

            items = sorted(
                path.iterdir(),
                key=lambda item: (
                    item.is_file(),
                    item.name.lower()
                )
            )

            for item in items:

                if item.is_dir():

                    folder_node = explorer.insert(
                        parent,
                        "end",
                        text=f"📁 {item.name}",
                        open=False
                    )

                    file_paths[folder_node] = item

                    add_directory(
                        folder_node,
                        item
                    )

                elif item.suffix.lower() == ".java":

                    file_node = explorer.insert(
                        parent,
                        "end",
                        text=f"☕ {item.name}"
                    )

                    file_paths[file_node] = item

        except PermissionError:
            pass

    add_directory(
        root_node,
        source_path
    )


def JADXanalysis():

    ctk.set_appearance_mode("dark")

    root = tk.Tk()

    root.title(".APK analytics")
    root.configure(bg=BG)
    root.geometry("1800x900")
    root.resizable(False, False)

    # NOTEBOOK STYLE

    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "TNotebook",
        background=BG,
        borderwidth=0
    )

    style.configure(
        "TNotebook.Tab",
        background="#1C1C1C",
        foreground="white",
        padding=[15, 6],
        borderwidth=0
    )

    style.map(
        "TNotebook.Tab",
        background=[
            ("selected", BG)
        ],
        foreground=[
            ("selected", "white")
        ]
    )

    # TREEVIEW STYLE

    style.configure(
        "Treeview",
        background=BG,
        foreground="#D4D4D4",
        fieldbackground=BG,
        borderwidth=0,
        rowheight=27,
        font=("Consolas", 10)
    )

    style.map(
        "Treeview",
        background=[
            ("selected", "#303030")
        ],
        foreground=[
            ("selected", "white")
        ]
    )

    # NOTEBOOK

    notebook = ttk.Notebook(root)

    notebook.pack(
        fill="both",
        expand=True
    )

    # SIDEBAR SETTINGS

    SIDEBAR_WIDTH = 320
    ANIMATION_SPEED = 25
    ANIMATION_DELAY = 10
    EDGE_TRIGGER = 8

    sidebar_x = -SIDEBAR_WIDTH
    hidden_x = -SIDEBAR_WIDTH
    visible_x = 0
    target_x = hidden_x

    animation_job = None

    # SIDEBAR

    sidebar = tk.Frame(
        root,
        bg=SIDEBAR_BG
    )

    sidebar.place(
        x=sidebar_x,
        y=0,
        width=SIDEBAR_WIDTH,
        relheight=1
    )

    # SIDEBAR ANIMATION

    def animate_sidebar():

        nonlocal sidebar_x, animation_job

        if sidebar_x < target_x:

            sidebar_x = min(
                sidebar_x + ANIMATION_SPEED,
                target_x
            )

        elif sidebar_x > target_x:

            sidebar_x = max(
                sidebar_x - ANIMATION_SPEED,
                target_x
            )

        sidebar.place_configure(
            x=sidebar_x
        )

        if sidebar_x != target_x:

            animation_job = root.after(
                ANIMATION_DELAY,
                animate_sidebar
            )

        else:

            animation_job = None

    # OPEN / CLOSE SIDEBAR

    def slide_sidebar(show):

        nonlocal target_x, animation_job

        new_target = visible_x if show else hidden_x

        if new_target == target_x:
            return

        target_x = new_target

        if animation_job is None:
            animate_sidebar()

    # MOUSE TRACKING

    def on_mouse_move(event):

        mouse_x = root.winfo_pointerx() - root.winfo_rootx()

        if mouse_x <= EDGE_TRIGGER:

            slide_sidebar(True)

        elif mouse_x > SIDEBAR_WIDTH:

            slide_sidebar(False)

    root.bind_all(
        "<Motion>",
        on_mouse_move
    )

    # SELECT FOLDER BUTTON

    button = ctk.CTkButton(
        sidebar,
        text="Select Folder",
        command=lambda: select_directory(
            notebook,
            lambda: slide_sidebar(False)
        ),
        fg_color="#121212",
        hover_color="#303030",
        text_color="white",
        width=250,
        height=40,
        corner_radius=5
    )

    button.place(
        x=30,
        y=10
    )
    root.mainloop()

if __name__ == "__main__":
    JADXanalysis()
