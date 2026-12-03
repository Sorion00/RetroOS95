import tkinter as tk
from tkinter import messagebox, filedialog, simpledialog, colorchooser
from datetime import datetime
import os, webbrowser, random

# Retro95 2.0 - a lightweight desktop simulation for Windows
BG = "#008080"
PANEL = "#c0c0c0"
DARK = "#808080"
BLUE = "#000080"
WHITE = "#ffffff"

class Retro95:
    def __init__(self, root):
        self.root = root
        root.title("Retro95")
        root.geometry("1000x650")
        root.minsize(720, 480)
        root.configure(bg=BG)
        self.windows = []
        self.start_open = False

        self.desktop = tk.Frame(root, bg=BG)
        self.desktop.pack(fill="both", expand=True)

        self.desktop_icons = tk.Frame(self.desktop, bg=BG)
        self.desktop_icons.place(x=16, y=16)

        self.add_icon("🗒", "Blocco note", self.notepad)
        self.add_icon("🌐", "Internet", self.internet)
        self.add_icon("📁", "Esplora file", self.explorer)
        self.add_icon("🎨", "Paint", self.paint)
        self.add_icon("💣", "Campo minato", self.minesweeper)
        self.add_icon("🧮", "Calcolatrice", self.calculator)
        self.add_icon("🗑", "Cestino", self.recycle_bin)
        self.add_icon("ℹ", "Informazioni", self.about)

        self.taskbar = tk.Frame(root, bg=PANEL, bd=2, relief="raised", height=42)
        self.taskbar.pack(side="bottom", fill="x")
        self.start_btn = tk.Button(self.taskbar, text="▦  Start", font=("Tahoma", 10, "bold"),
                                   bg=PANEL, relief="raised", command=self.start_menu)
        self.start_btn.pack(side="left", padx=3, pady=3)
        self.task_buttons = tk.Frame(self.taskbar, bg=PANEL)
        self.task_buttons.pack(side="left", fill="x", expand=True)
        self.clock = tk.Label(self.taskbar, bg=PANEL, relief="sunken", padx=10)
        self.clock.pack(side="right", padx=4, pady=4)
        self.update_clock()

    def add_icon(self, symbol, label, action):
        b = tk.Button(self.desktop_icons, text=f"{symbol}\n{label}", width=12, height=3,
                      bg=BG, fg=WHITE, activebackground=BG, activeforeground=WHITE,
                      relief="flat", font=("Tahoma", 9), command=action, cursor="hand2")
        b.pack(anchor="nw", pady=2)

    def make_window(self, title, size="500x350"):
        w = tk.Toplevel(self.root)
        w.title(title)
        w.geometry(size)
        w.configure(bg=PANEL)
        w.transient(self.root)
        self.windows.append(w)
        w.protocol("WM_DELETE_WINDOW", w.destroy)
        return w

    def notepad(self):
        w = self.make_window("Blocco note - Retro95", "620x420")
        bar = tk.Frame(w, bg=PANEL)
        bar.pack(fill="x", padx=6, pady=5)
        tk.Button(bar, text="Apri", command=lambda: self.open_text(t)).pack(side="left", padx=2)
        tk.Button(bar, text="Salva", command=lambda: self.save_text(t)).pack(side="left", padx=2)
        t = tk.Text(w, font=("Consolas", 11), wrap="word", bd=2, relief="sunken")
        t.pack(fill="both", expand=True, padx=7, pady=(0,7))
        t.insert("1.0", "Benvenuto in Retro95 2.0!\n\nQuesto è il Blocco note.")

    def open_text(self, widget):
        path = filedialog.askopenfilename(filetypes=[("File di testo", "*.txt"), ("Tutti i file", "*.*")])
        if path:
            try:
                widget.delete("1.0", "end")
                widget.insert("1.0", pathlib_read(path))
            except Exception as e:
                messagebox.showerror("Errore", str(e))

    def save_text(self, widget):
        path = filedialog.asksaveasfilename(defaultextension=".txt",
             filetypes=[("File di testo", "*.txt"), ("Tutti i file", "*.*")])
        if path:
            try:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(widget.get("1.0", "end-1c"))
                messagebox.showinfo("Blocco note", "File salvato!")
            except Exception as e:
                messagebox.showerror("Errore", str(e))

    def internet(self):
        w = self.make_window("Internet - Retro95", "430x190")
        tk.Label(w, text="Connettiti al Web", bg=PANEL, font=("Tahoma", 13, "bold")).pack(pady=(15,5))
        tk.Label(w, text="Inserisci un indirizzo o una ricerca:", bg=PANEL).pack()
        entry = tk.Entry(w, font=("Tahoma", 11), width=44)
        entry.pack(padx=15, pady=8)
        entry.insert(0, "https://www.google.com")
        def go():
            value = entry.get().strip()
            if not value:
                return
            if " " in value and "://" not in value:
                value = "https://www.google.com/search?q=" + value.replace(" ", "+")
            elif "://" not in value:
                value = "https://" + value
            try:
                webbrowser.open(value, new=2)
                messagebox.showinfo("Internet", "Pagina aperta nel browser installato sul PC.\nLa connessione usa la tua vera connessione Internet.")
            except Exception as e:
                messagebox.showerror("Internet", f"Impossibile aprire il browser:\n{e}")
        entry.bind("<Return>", lambda e: go())
        tk.Button(w, text="Apri nel browser", command=go, bg=PANEL).pack(pady=5)
        tk.Label(w, text="Nota: per compatibilità, i siti si aprono nel browser predefinito di Windows.",
                 bg=PANEL, fg="#333333", wraplength=390).pack(pady=5)

    def explorer(self):
        w = self.make_window("Esplora file", "390x210")
        tk.Label(w, text="Apri una cartella del computer", bg=PANEL,
                 font=("Tahoma", 11, "bold")).pack(pady=18)
        tk.Button(w, text="Scegli cartella...", command=self.open_folder, bg=PANEL).pack(pady=5)
        tk.Button(w, text="Apri cartella Documenti", command=lambda: self.open_path(os.path.expanduser("~/Documents")),
                  bg=PANEL).pack(pady=5)

    def open_folder(self):
        path = filedialog.askdirectory()
        if path: self.open_path(path)

    def open_path(self, path):
        if not os.path.exists(path):
            messagebox.showinfo("Esplora file", "La cartella non esiste ancora.")
            return
        try:
            if os.name == "nt": os.startfile(path)
            else: webbrowser.open("file://" + os.path.abspath(path))
        except Exception as e: messagebox.showerror("Esplora file", str(e))

    def paint(self):
        w = self.make_window("Paint - Retro95", "650x470")
        color = {"value": "#000000"}
        tools = tk.Frame(w, bg=PANEL); tools.pack(fill="x", padx=5, pady=5)
        canvas = tk.Canvas(w, bg="white", bd=2, relief="sunken", cursor="cross")
        canvas.pack(fill="both", expand=True, padx=7, pady=(0,7))
        def choose():
            c = colorchooser.askcolor()[1]
            if c: color["value"] = c
        def clear(): canvas.delete("all")
        tk.Button(tools, text="Colore", command=choose).pack(side="left", padx=3)
        tk.Button(tools, text="Pulisci", command=clear).pack(side="left", padx=3)
        state = {"x": None, "y": None}
        def down(e): state.update(x=e.x, y=e.y)
        def move(e):
            if state["x"] is not None:
                canvas.create_line(state["x"], state["y"], e.x, e.y,
                    fill=color["value"], width=3, capstyle="round", smooth=True)
                state.update(x=e.x, y=e.y)
        def up(e): state.update(x=None, y=None)
        canvas.bind("<Button-1>", down); canvas.bind("<B1-Motion>", move); canvas.bind("<ButtonRelease-1>", up)

    def calculator(self):
        w = self.make_window("Calcolatrice", "300x270")
        expr = tk.StringVar()
        tk.Entry(w, textvariable=expr, font=("Tahoma", 18), justify="right").pack(fill="x", padx=8, pady=8)
        grid = tk.Frame(w, bg=PANEL); grid.pack(expand=True)
        keys = ["7","8","9","/","4","5","6","*","1","2","3","-","0",".","C","+","(",")","="]
        for i, key in enumerate(keys):
            def press(k=key):
                if k == "C": expr.set("")
                elif k == "=":
                    try:
                        s = expr.get()
                        if not s or any(c not in "0123456789.+-*/() " for c in s): raise ValueError()
                        expr.set(str(eval(s, {"__builtins__": {}}, {})))
                    except Exception: expr.set("Errore")
                else: expr.set(expr.get() + k)
            tk.Button(grid, text=key, width=5, bg=PANEL, command=press).grid(row=i//4, column=i%4, padx=2, pady=2)

    def minesweeper(self):
        w = self.make_window("Campo minato - Retro95", "310x360")
        tk.Label(w, text="Campo minato (versione mini)", bg=PANEL,
                 font=("Tahoma", 11, "bold")).pack(pady=7)
        frame = tk.Frame(w, bg=PANEL); frame.pack()
        mines = set(random.sample(range(64), 10))
        revealed = set()
        def reveal(i, btn):
            if i in revealed: return
            revealed.add(i)
            if i in mines:
                btn.config(text="✹", bg="#ff7777", state="disabled")
                messagebox.showinfo("Campo minato", "Hai trovato una mina! Premi Nuova partita per riprovare.")
                for child in frame.winfo_children(): child.config(state="disabled")
                return
            r, c = divmod(i, 8)
            count = sum((rr*8+cc) in mines for rr in range(max(0,r-1), min(8,r+2))
                        for cc in range(max(0,c-1), min(8,c+2)) if (rr,cc)!=(r,c))
            btn.config(text=str(count) if count else "", bg="#d6d6d6", relief="sunken", state="disabled")
            if len(revealed) == 54: messagebox.showinfo("Campo minato", "Hai vinto!")
        def new_game():
            nonlocal mines, revealed
            mines = set(random.sample(range(64), 10)); revealed = set()
            for i, b in enumerate(frame.winfo_children()):
                b.config(text="", bg=PANEL, relief="raised", state="normal",
                         command=lambda j=i, bb=b: reveal(j, bb))
        for i in range(64):
            tk.Button(frame, width=2, height=1, bg=PANEL,
                      command=lambda j=i: reveal(j, frame.winfo_children()[j])).grid(row=i//8, column=i%8, padx=1, pady=1)
        tk.Button(w, text="Nuova partita", command=new_game, bg=PANEL).pack(pady=8)

    def recycle_bin(self):
        w = self.make_window("Cestino", "360x180")
        tk.Label(w, text="Il cestino è vuoto.", bg=PANEL, font=("Tahoma", 12)).pack(expand=True)
        tk.Label(w, text="Questa versione non elimina i file reali del PC.", bg=PANEL,
                 fg="#444444").pack(pady=8)

    def about(self):
        messagebox.showinfo("Informazioni su Retro95",
            "Retro95 2.0\nDesktop simulato ispirato a Windows 95.\n\n"
            "Include Blocco note, Internet, Esplora file, Paint, Campo minato e Calcolatrice.\n"
            "Internet usa il browser predefinito del PC: la connessione è reale.\n\n"
            "Retro95 è un'applicazione Windows, non un sistema operativo autonomo.")

    def start_menu(self):
        menu = tk.Menu(self.root, tearoff=0, font=("Tahoma", 10))
        menu.add_command(label="Programmi", command=self.show_programs)
        menu.add_command(label="Internet", command=self.internet)
        menu.add_command(label="Documenti", command=self.explorer)
        menu.add_separator()
        menu.add_command(label="Informazioni", command=self.about)
        menu.add_command(label="Arresta il sistema", command=self.root.destroy)
        try:
            menu.tk_popup(self.start_btn.winfo_rootx(), self.start_btn.winfo_rooty()-menu.winfo_reqheight())
        finally:
            menu.grab_release()

    def show_programs(self):
        w = self.make_window("Programmi", "260x300")
        for label, fn in [("Blocco note", self.notepad), ("Internet", self.internet),
                          ("Esplora file", self.explorer), ("Paint", self.paint),
                          ("Campo minato", self.minesweeper), ("Calcolatrice", self.calculator)]:
            tk.Button(w, text=label, anchor="w", bg=PANEL, command=fn).pack(fill="x", padx=10, pady=3)

    def update_clock(self):
        self.clock.config(text=datetime.now().strftime("%H:%M"))
        self.root.after(1000, self.update_clock)

def pathlib_read(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

if __name__ == "__main__":
    root = tk.Tk()
    app = Retro95(root)
    root.mainloop()
