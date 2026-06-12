from tkinter import *
from tkinter import filedialog
from tkinter import colorchooser
from tkinter import messagebox
from tkinter import font

# ---------------- FILE FUNCTIONS ----------------

def new_file():
    text_area.delete(1.0, END)


def open_file():
    file = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt")]
    )

    if file:
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()
  
        text_area.delete(1.0, END)
        text_area.insert(END, content)


def save_file():
    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file:
        with open(file, "w", encoding="utf-8") as f:
            f.write(text_area.get(1.0, END))


# ---------------- FONT FUNCTIONS ----------------

def increase_font():
    current_size = my_font["size"]
    my_font.configure(size=current_size + 2)


def decrease_font():
    current_size = my_font["size"]

    if current_size > 8:
        my_font.configure(size=current_size - 2)


# ---------------- COLOR FUNCTION ----------------

def change_color():
    color = colorchooser.askcolor()[1]

    if color:
        text_area.config(fg=color)


# ---------------- ABOUT FUNCTION ----------------

def about():
    messagebox.showinfo(
        "About",
        "Simple Text Editor\nMade using Python Tkinter"
    )


# ---------------- MAIN WINDOW ----------------

root = Tk()
root.title("Simple Text Editor")
root.geometry("800x600")

# Text Area
text_area = Text(root, undo=True)
text_area.pack(fill=BOTH, expand=True)

# Font
my_font = font.Font(
    family="Arial",
    size=12
)

text_area.config(font=my_font)

# ---------------- MENU BAR ----------------

menu_bar = Menu(root)

# ---------------- FILE MENU ----------------

file_menu = Menu(menu_bar , tearoff=0 )

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)

file_menu.add_separator()

file_menu.add_command(label="Exit", command=root.quit)

menu_bar.add_cascade(label="File", menu=file_menu)

# ---------------- EDIT MENU ----------------

edit_menu = Menu(menu_bar, tearoff=0)

edit_menu.add_command(
    label="Undo",
    command=text_area.edit_undo
)

edit_menu.add_command(
    label="Redo",
    command=text_area.edit_redo
)

edit_menu.add_separator()

edit_menu.add_command(
    label="Cut",
    command=lambda: text_area.event_generate("<<Cut>>")
)

edit_menu.add_command(
    label="Copy",
    command=lambda: text_area.event_generate("<<Copy>>")
)

edit_menu.add_command(
    label="Paste",
    command=lambda: text_area.event_generate("<<Paste>>")
)

menu_bar.add_cascade(label="Edit", menu=edit_menu)

# ---------------- FORMAT MENU ----------------

format_menu = Menu(menu_bar, tearoff=0)

format_menu.add_command(
    label="Text Color",
    command=change_color
)

menu_bar.add_cascade(label="Format", menu=format_menu)

# ---------------- VIEW MENU ----------------

view_menu = Menu(menu_bar, tearoff=0)

view_menu.add_command(
    label="Zoom In",
    command=increase_font
)

view_menu.add_command(
    label="Zoom Out",
    command=decrease_font
)

menu_bar.add_cascade(label="View", menu=view_menu)

# ---------------- HELP MENU ----------------

help_menu = Menu(menu_bar, tearoff=0)

help_menu.add_command(
    label="About",
    command=about
)

menu_bar.add_cascade(label="Help", menu=help_menu)

# ---------------- ATTACH MENU ----------------

root.config(menu=menu_bar)

# ---------------- RUN APP ----------------

root.mainloop() 


