import os
import sys
import webbrowser
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
from datetime import datetime
import random

APP_NAME = "Retro95"

class Retro95:
    def __init__(self, root):
        self.root = root
        self.root.title("Retro95")
        self.root.geometry("1000x650")
        self.root.minsize(760, 500)
        self.root.configure(bg="#008080")
        self.windows = []
        self.make_desktop()
        self.update_clock()

    def make_desktop(self):
        self.desktop = tk.Frame(self.root, bg="#008080")
        self.desktop.pack(fill="both", expand=True)

        icons = [
            ("📝", "Blocco note", self.notepad),
            ("🧮", "Calcolatrice", self.calculator),
            ("💣", "Campo minato", self.minesweeper),
            ("🎨", "Paint", self.paint),
            ("📁", "Esplora file", self.explorer),
            ("🌐", "Internet", self.internet),
            ("🗑️", "Cestino", self.recycle_bin),
            ("ℹ️", "Informazioni", self.about),
        ]
        for i, (emoji, name, command) in enumerate(icons):
            b = tk.Button(self.desktop, text=f"{emoji}\n{name}", command=command,
                          bg="#008080", fg="white", activebackground="#006666",
                          activeforeground="white", relief="flat", bd=0,
                          font=("MS Sans Serif", 10), width=12, height=4,
                          cursor="hand2")
            b.place(x=18 + (i // 5) * 112, y=18 + (i % 5) * 92)

        self.taskbar = tk.Frame(self.root, bg="#c0c0c0", height=42,
                                relief="raised", bd=2)
        self.taskbar.pack(side="bottom", fill="x")
        self.taskbar.pack_propagate(False)

        self.start_button = tk.Button(self.taskbar, text="▣ Start", command=self.start_menu,
                                       font=("MS Sans Serif", 10, "bold"),
                                       relief="raised", bd=2, padx=10)
        self.start_button.pack(side="left", padx=4, pady=3)

        tk.Frame(self.taskbar, bg="#808080", width=2).pack(side="left", fill="y", pady=5)
        self.clock = tk.Label(self.taskbar, text="", bg="#c0c0c0",
                              relief="sunken", bd=1, font=("MS Sans Serif", 9),
                              padx=10)
        self.clock.pack(side="right", padx=5, pady=4)

    def update_clock(self):
        self.clock.config(text=datetime.now().strftime("%H:%M"))
        self.root.after(1000, self.update_clock)

    def start_menu(self):
        menu = tk.Menu(self.root, tearoff=0, font=("MS Sans Serif", 10))
        for name, cmd in [
            ("Blocco note", self.notepad), ("Calcolatrice", self.calculator),
            ("Campo minato", self.minesweeper), ("Paint", self.paint),
            ("Esplora file", self.explorer), ("Internet", self.internet),
            ("Informazioni su Retro95", self.about)
        ]:
            menu.add_command(label=name, command=cmd)
        menu.add_separator()
        menu.add_command(label="Esci", command=self.root.destroy)
        try:
            menu.tk_popup(self.start_button.winfo_rootx(),
                          self.start_button.winfo_rooty() - menu.winfo_reqheight())
        finally:
            menu.grab_release()

    def make_window(self, title, size="600x420"):
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry(size)
        win.configure(bg="#c0c0c0")
        win.minsize(360, 240)
        win.transient(self.root)
        self.windows.append(win)
        return win

    def notepad(self):
        win = self.make_window("Blocco note - Retro95", "700x500")
        toolbar = tk.Frame(win, bg="#c0c0c0")
        toolbar.pack(fill="x", padx=5, pady=5)
        text = tk.Text(win, wrap="word", font=("Consolas", 11), undo=True)
        text.pack(fill="both", expand=True, padx=5, pady=(0, 5))
        current = {"path": None}

        def open_file():
            path = filedialog.askopenfilename(filetypes=[("File di testo", "*.txt"), ("Tutti i file", "*.*")])
            if path:
                with open(path, "r", encoding="utf-8", errors="replace") as f:
                    text.delete("1.0", "end")
                    text.insert("1.0", f.read())
                current["path"] = path
                win.title(os.path.basename(path) + " - Blocco note")

        def save_file():
            path = current["path"] or filedialog.asksaveasfilename(defaultextension=".txt",
                filetypes=[("File di testo", "*.txt"), ("Tutti i file", "*.*")])
            if path:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text.get("1.0", "end-1c"))
                current["path"] = path
                messagebox.showinfo("Blocco note", "File salvato.", parent=win)

        tk.Button(toolbar, text="Apri", command=open_file, relief="raised").pack(side="left", padx=2)
        tk.Button(toolbar, text="Salva", command=save_file, relief="raised").pack(side="left", padx=2)
        tk.Button(toolbar, text="Nuovo", command=lambda: text.delete("1.0", "end"), relief="raised").pack(side="left", padx=2)

    def calculator(self):
        win = self.make_window("Calcolatrice", "330x410")
        display = tk.Entry(win, font=("Consolas", 22), justify="right", bd=3)
        display.pack(fill="x", padx=10, pady=10, ipady=8)
        grid = tk.Frame(win, bg="#c0c0c0")
        grid.pack(fill="both", expand=True, padx=8, pady=5)
        keys = ["7","8","9","÷","4","5","6","×","1","2","3","−","C","0","=","+"]
        for idx, key in enumerate(keys):
            def action(k=key):
                if k == "C":
                    display.delete(0, "end")
                elif k == "=":
                    try:
                        expr = display.get().replace("×", "*").replace("÷", "/").replace("−", "-")
                        if not all(c in "0123456789.+-*/() " for c in expr):
                            raise ValueError()
                        result = eval(expr, {"__builtins__": {}}, {})
                        display.delete(0, "end")
                        display.insert(0, str(result))
                    except Exception:
                        display.delete(0, "end")
                        display.insert(0, "Errore")
                else:
                    display.insert("end", {"×":"×", "÷":"÷", "−":"−"}.get(k, k))
            btn = tk.Button(grid, text=key, command=action, font=("MS Sans Serif", 14),
                            relief="raised", bd=3)
            btn.grid(row=idx//4, column=idx%4, sticky="nsew", padx=3, pady=3)
        for i in range(4):
            grid.columnconfigure(i, weight=1)
            grid.rowconfigure(i, weight=1)

    def minesweeper(self):
        win = self.make_window("Campo minato", "360x420")
        info = tk.Label(win, text="Trova le caselle sicure!", bg="#c0c0c0", font=("MS Sans Serif", 11))
        info.pack(pady=8)
        board = tk.Frame(win, bg="#c0c0c0")
        board.pack(pady=8)
        size, mine_count = 8, 10
        mines = set(random.sample(range(size*size), mine_count))
        opened = set()
        buttons = []
        def reveal(i):
            if i in opened:
                return
            opened.add(i)
            if i in mines:
                buttons[i].config(text="✹", bg="#ff7777")
                info.config(text="Hai trovato una mina! Premi Nuova partita.")
                for m in mines:
                    buttons[m].config(text="✹")
                return
            r, c = divmod(i, size)
            count = sum((rr*size+cc) in mines for rr in range(max(0,r-1), min(size,r+2))
                        for cc in range(max(0,c-1), min(size,c+2)))
            buttons[i].config(text=str(count) if count else "", bg="#d0d0d0", relief="sunken")
            if len(opened) == size*size-mine_count:
                info.config(text="Hai vinto!")
        for i in range(size*size):
            b = tk.Button(board, text="", width=3, height=1, relief="raised",
                          command=lambda n=i: reveal(n))
            b.grid(row=i//size, column=i%size, padx=1, pady=1)
            buttons.append(b)
        tk.Button(win, text="Nuova partita", command=lambda: (win.destroy(), self.minesweeper())).pack(pady=6)

    def paint(self):
        win = self.make_window("Paint", "700x500")
        bar = tk.Frame(win, bg="#c0c0c0")
        bar.pack(fill="x", padx=5, pady=5)
        color = {"value": "black"}
        canvas = tk.Canvas(win, bg="white", cursor="cross")
        canvas.pack(fill="both", expand=True, padx=5, pady=(0,5))
        last = {"x": None, "y": None}
        def choose(c):
            color["value"] = c
        for c in ["black", "red", "blue", "green", "purple"]:
            tk.Button(bar, text=c.capitalize(), command=lambda x=c: choose(x)).pack(side="left", padx=2)
        tk.Button(bar, text="Cancella", command=lambda: canvas.delete("all")).pack(side="right")
        def down(e):
            last["x"], last["y"] = e.x, e.y
        def move(e):
            if last["x"] is not None:
                canvas.create_line(last["x"], last["y"], e.x, e.y,
                                   fill=color["value"], width=3, capstyle="round", smooth=True)
                last["x"], last["y"] = e.x, e.y
        def up(e):
            last["x"] = last["y"] = None
        canvas.bind("<Button-1>", down)
        canvas.bind("<B1-Motion>", move)
        canvas.bind("<ButtonRelease-1>", up)

    def explorer(self):
        path = filedialog.askdirectory(title="Scegli una cartella da esplorare")
        if path:
            try:
                os.startfile(path)
            except Exception:
                messagebox.showinfo("Esplora file", path)

    def internet(self):
        win = self.make_window("Internet", "480x190")
        tk.Label(win, text="Apri un sito o cerca sul Web:", bg="#c0c0c0",
                 font=("MS Sans Serif", 11)).pack(pady=(18, 8))
        entry = tk.Entry(win, font=("Arial", 12))
        entry.pack(fill="x", padx=18, ipady=5)
        entry.insert(0, "https://www.google.com")
        def go():
            value = entry.get().strip()
            if not value:
                return
            if " " in value:
                value = "https://www.google.com/search?q=" + value.replace(" ", "+")
            elif "://" not in value:
                value = "https://" + value
            webbrowser.open(value)
        tk.Button(win, text="Apri nel browser", command=go).pack(pady=12)

    def recycle_bin(self):
        win = self.make_window("Cestino", "380x220")
        tk.Label(win, text="Il cestino demo è vuoto.", bg="#c0c0c0",
                 font=("MS Sans Serif", 12)).pack(expand=True)

    def about(self):
        messagebox.showinfo("Informazioni su Retro95",
            "Retro95 2.1\nUn'applicazione desktop ispirata a Windows 95.\n"
            "Non è un sistema operativo autonomo.\n\nInternet si apre nel browser predefinito.")

def main():
    root = tk.Tk()
    Retro95(root)
    root.mainloop()

if __name__ == "__main__":
    main()
