import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import font


class BlogWriterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Blog Writer Pro")
        self.root.geometry("1000x700")

        self.current_file = None

        self.create_menu()
        self.create_toolbar()
        self.create_editor()
        self.create_statusbar()

    def create_menu(self):
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="New", command=self.new_file)
        file_menu.add_command(label="Open", command=self.open_file)
        file_menu.add_command(label="Save", command=self.save_file)
        file_menu.add_command(label="Save As", command=self.save_as_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        menubar.add_cascade(label="File", menu=file_menu)
        self.root.config(menu=menubar)

    def create_toolbar(self):
        toolbar = tk.Frame(self.root)
        toolbar.pack(fill="x")

        bold_btn = tk.Button(toolbar, text="Bold", command=self.make_bold)
        bold_btn.pack(side="left", padx=5, pady=5)

        italic_btn = tk.Button(toolbar, text="Italic", command=self.make_italic)
        italic_btn.pack(side="left", padx=5)

        count_btn = tk.Button(toolbar, text="Word Count", command=self.word_count)
        count_btn.pack(side="left", padx=5)

        dark_btn = tk.Button(toolbar, text="Dark Mode", command=self.dark_mode)
        dark_btn.pack(side="left", padx=5)

        light_btn = tk.Button(toolbar, text="Light Mode", command=self.light_mode)
        light_btn.pack(side="left", padx=5)

    def create_editor(self):
        self.text_area = tk.Text(
            self.root,
            wrap="word",
            undo=True,
            font=("Arial", 14)
        )
        self.text_area.pack(expand=True, fill="both")

        self.bold_font = font.Font(self.text_area, self.text_area.cget("font"))
        self.bold_font.configure(weight="bold")

        self.italic_font = font.Font(self.text_area, self.text_area.cget("font"))
        self.italic_font.configure(slant="italic")

        self.text_area.tag_configure("bold", font=self.bold_font)
        self.text_area.tag_configure("italic", font=self.italic_font)

    def create_statusbar(self):
        self.status = tk.Label(self.root, text="Ready", anchor="w")
        self.status.pack(fill="x")

    def new_file(self):
        self.text_area.delete(1.0, tk.END)
        self.current_file = None

    def open_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Text Files", "*.txt")]
        )

        if file_path:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, content)
            self.current_file = file_path

    def save_file(self):
        if self.current_file:
            content = self.text_area.get(1.0, tk.END)
            with open(self.current_file, "w", encoding="utf-8") as file:
                file.write(content)
        else:
            self.save_as_file()

    def save_as_file(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")]
        )

        if file_path:
            content = self.text_area.get(1.0, tk.END)
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(content)

            self.current_file = file_path

    def make_bold(self):
        try:
            start = self.text_area.index("sel.first")
            end = self.text_area.index("sel.last")
            self.text_area.tag_add("bold", start, end)
        except tk.TclError:
            pass

    def make_italic(self):
        try:
            start = self.text_area.index("sel.first")
            end = self.text_area.index("sel.last")
            self.text_area.tag_add("italic", start, end)
        except tk.TclError:
            pass

    def word_count(self):
        text = self.text_area.get(1.0, tk.END)
        words = len(text.split())
        messagebox.showinfo("Word Count", f"Total Words: {words}")

    def dark_mode(self):
        self.text_area.config(
            bg="#1e1e1e",
            fg="white",
            insertbackground="white"
        )

    def light_mode(self):
        self.text_area.config(
            bg="white",
            fg="black",
            insertbackground="black"
        )


root = tk.Tk()
app = BlogWriterApp(root)
root.mainloop()