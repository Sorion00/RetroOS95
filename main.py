import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from datetime import datetime
import random
import threading
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

APP_TITLE = "Retro95"
DATA_DIR = Path.home() / "Retro95_Data"
DATA_DIR.mkdir(exist_ok=True)

TEAL = "#008080"
GREY = "#c0c0c0"
DARK = "#000080"
WHITE = "#ffffff"

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self.skip += 1
        if tag in ("p", "div", "br", "h1", "h2", "h3", "li"):
            self.parts.append("\n")
    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self.skip:
            self.skip -= 1
        if tag in ("p", "div", "h1", "h2", "h3", "li"):
            self.parts.append("\n")
    def handle_data(self, data):
        if not self.skip:
            clean = " ".join(data.split())
            if clean:
                self.parts.append(clean + " ")
    def text(self):
        return "".join(self.parts).strip()

class Retro95:
    def __init__(self, root):
        self.root = root
        self.root.title("Retro95")
        self.root.geometry("1050x700")
        self.root.minsize(800, 560)
        self.root.configure(bg=TEAL)
        self.make_desktop()
        self.tick_clock()

    def make_desktop(self):
        self.desktop = tk.Frame(self.root, bg=TEAL)
        self.desktop.pack(fill="both", expand=True)

        title = tk.Label(self.desktop, text="Retro95", bg=TEAL, fg=WHITE,
                         font=("MS Sans Serif", 22, "bold"))
        title.place(x=18, y=12)
        subtitle = tk.Label(self.desktop, text="Un piccolo mondo rétro, tutto dentro questa app",
                            bg=TEAL, fg=WHITE, font=("MS Sans Serif", 10))
        subtitle.place(x=20, y=52)

        icons = [
            ("📝", "Blocco note", self.notepad),
            ("🧮", "Calcolatrice", self.calculator),
            ("💣", "Campo minato", self.minesweeper),
            ("🎨", "Paint", self.paint),
            ("📁", "Esplora file", self.explorer),
            ("🌐", "Internet", self.browser),
            ("🗑️", "Cestino", self.recycle_bin),
            ("ℹ️", "Informazioni", self.about),
        ]
        for i, (emoji, name, command) in enumerate(icons):
            col, row = i // 5, i % 5
            btn = tk.Button(self.desktop, text=f"{emoji}\n{name}", command=command,
                            bg=TEAL, fg=WHITE, activebackground="#006666",
                            activeforeground=WHITE, relief="flat", bd=0,
                            font=("MS Sans Serif", 10), width=13, height=4,
                            cursor="hand2")
            btn.place(x=18 + col * 125, y=92 + row * 92)

        self.taskbar = tk.Frame(self.root, bg=GREY, height=44, relief="raised", bd=2)
        self.taskbar.pack(side="bottom", fill="x")
        self.taskbar.pack_propagate(False)
        self.start_button = tk.Button(self.taskbar, text="▣ Start", command=self.start_menu,
                                       font=("MS Sans Serif", 10, "bold"),
                                       relief="raised", bd=2, padx=10)
        self.start_button.pack(side="left", padx=4, pady=3)
        tk.Frame(self.taskbar, bg="#808080", width=2).pack(side="left", fill="y", pady=5)
        self.clock = tk.Label(self.taskbar, text="", bg=GREY, relief="sunken", bd=1,
                              font=("MS Sans Serif", 9), padx=10)
        self.clock.pack(side="right", padx=5, pady=4)

    def tick_clock(self):
        self.clock.config(text=datetime.now().strftime("%H:%M"))
        self.root.after(1000, self.tick_clock)

    def start_menu(self):
        menu = tk.Menu(self.root, tearoff=0, font=("MS Sans Serif", 10))
        for name, cmd in [
            ("Blocco note", self.notepad), ("Calcolatrice", self.calculator),
            ("Campo minato", self.minesweeper), ("Paint", self.paint),
            ("Esplora file", self.explorer), ("Internet", self.browser),
            ("Cestino", self.recycle_bin), ("Informazioni", self.about)
        ]:
            menu.add_command(label=name, command=cmd)
        menu.add_separator()
        menu.add_command(label="Esci da Retro95", command=self.root.destroy)
        try:
            menu.tk_popup(self.start_button.winfo_rootx(),
                          self.start_button.winfo_rooty() - menu.winfo_reqheight())
        finally:
            menu.grab_release()

    def make_window(self, title, size="650x460"):
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry(size)
        win.minsize(420, 300)
        win.configure(bg=GREY)
        return win

    def notepad(self, path=None):
        win = self.make_window("Blocco note - Retro95", "720x520")
        bar = tk.Frame(win, bg=GREY)
        bar.pack(fill="x", padx=5, pady=5)
        text = tk.Text(win, wrap="word", font=("Consolas", 11), undo=True)
        text.pack(fill="both", expand=True, padx=5, pady=(0, 5))
        current = {"path": Path(path) if path else None}

        def load_file(p):
            try:
                text.delete("1.0", "end")
                text.insert("1.0", p.read_text(encoding="utf-8", errors="replace"))
                current["path"] = p
                win.title(f"{p.name} - Blocco note")
            except Exception as e:
                messagebox.showerror("Retro95", f"Impossibile aprire il file:\n{e}", parent=win)

        def save():
            p = current["path"]
            if p is None:
                name = simpledialog.askstring("Salva", "Nome del file (es. appunti.txt):", parent=win)
                if not name:
                    return
                if not name.lower().endswith(".txt"):
                    name += ".txt"
                p = DATA_DIR / name
            try:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text.get("1.0", "end-1c"), encoding="utf-8")
                current["path"] = p
                win.title(f"{p.name} - Blocco note")
                messagebox.showinfo("Retro95", "File salvato nella cartella dati di Retro95.", parent=win)
            except Exception as e:
                messagebox.showerror("Retro95", f"Errore durante il salvataggio:\n{e}", parent=win)

        tk.Button(bar, text="Salva", command=save, relief="raised").pack(side="left", padx=2)
        tk.Button(bar, text="Nuovo", command=lambda: (text.delete("1.0", "end"), current.update(path=None)),
                  relief="raised").pack(side="left", padx=2)
        if path:
            load_file(Path(path))

    def calculator(self):
        win = self.make_window("Calcolatrice - Retro95", "340x420")
        display = tk.Entry(win, font=("Consolas", 22), justify="right", bd=3)
        display.pack(fill="x", padx=10, pady=10, ipady=8)
        grid = tk.Frame(win, bg=GREY)
        grid.pack(fill="both", expand=True, padx=8, pady=5)
        keys = ["7","8","9","÷","4","5","6","×","1","2","3","−","C","0","=","+"]
        for idx, key in enumerate(keys):
            def action(k=key):
                if k == "C":
                    display.delete(0, "end")
                elif k == "=":
                    try:
                        expr = display.get().replace("×", "*").replace("÷", "/").replace("−", "-")
                        if not expr or not all(c in "0123456789.+-*/() " for c in expr):
                            raise ValueError()
                        result = eval(expr, {"__builtins__": {}}, {})
                        display.delete(0, "end")
                        display.insert(0, str(result))
                    except Exception:
                        display.delete(0, "end")
                        display.insert(0, "Errore")
                else:
                    display.insert("end", key)
            tk.Button(grid, text=key, command=action, font=("MS Sans Serif", 14),
                      relief="raised", bd=3).grid(row=idx//4, column=idx%4, sticky="nsew", padx=3, pady=3)
        for i in range(4):
            grid.columnconfigure(i, weight=1)
            grid.rowconfigure(i, weight=1)

    def minesweeper(self):
        win = self.make_window("Campo minato - Retro95", "390x450")
        info = tk.Label(win, text="Trova le caselle sicure!", bg=GREY, font=("MS Sans Serif", 11))
        info.pack(pady=8)
        board = tk.Frame(win, bg=GREY)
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
        win = self.make_window("Paint - Retro95", "720x520")
        bar = tk.Frame(win, bg=GREY)
        bar.pack(fill="x", padx=5, pady=5)
        color = {"value": "black"}
        canvas = tk.Canvas(win, bg="white", cursor="cross")
        canvas.pack(fill="both", expand=True, padx=5, pady=(0,5))
        last = {"x": None, "y": None}
        for c in ["black", "red", "blue", "green", "purple"]:
            tk.Button(bar, text=c.capitalize(), command=lambda x=c: color.update(value=x)).pack(side="left", padx=2)
        tk.Button(bar, text="Cancella", command=lambda: canvas.delete("all")).pack(side="right")
        def down(e): last.update(x=e.x, y=e.y)
        def move(e):
            if last["x"] is not None:
                canvas.create_line(last["x"], last["y"], e.x, e.y, fill=color["value"],
                                   width=3, capstyle="round", smooth=True)
                last.update(x=e.x, y=e.y)
        def up(e): last.update(x=None, y=None)
        canvas.bind("<Button-1>", down)
        canvas.bind("<B1-Motion>", move)
        canvas.bind("<ButtonRelease-1>", up)

    def explorer(self, start_dir=None):
        win = self.make_window("Esplora file - Retro95", "760x520")
        current = {"path": Path(start_dir) if start_dir else DATA_DIR}
        top = tk.Frame(win, bg=GREY)
        top.pack(fill="x", padx=6, pady=6)
        path_label = tk.Label(top, text="", bg=GREY, anchor="w")
        path_label.pack(side="left", fill="x", expand=True)
        listing = tk.Listbox(win, font=("MS Sans Serif", 11), selectmode="browse")
        listing.pack(fill="both", expand=True, padx=6, pady=(0,6))
        status = tk.Label(win, text="I file qui sono separati dai file e dai programmi di Windows.",
                          bg=GREY, anchor="w")
        status.pack(fill="x", padx=6, pady=(0,6))
        entries = []

        def refresh():
            listing.delete(0, "end")
            entries.clear()
            path_label.config(text=f"Retro95:\\{current['path'].relative_to(DATA_DIR) if current['path'] != DATA_DIR else ''}")
            if current["path"] != DATA_DIR:
                listing.insert("end", "⬆  .. (Cartella superiore)")
                entries.append(("up", current["path"].parent))
            try:
                children = sorted(current["path"].iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
            except Exception:
                children = []
            for p in children:
                entries.append(("dir" if p.is_dir() else "file", p))
                listing.insert("end", ("📁  " if p.is_dir() else "📄  ") + p.name)

        def selected():
            sel = listing.curselection()
            return entries[sel[0]] if sel and sel[0] < len(entries) else None

        def open_selected(event=None):
            item = selected()
            if not item: return
            kind, p = item
            if kind == "up" or kind == "dir":
                current["path"] = p
                refresh()
            elif p.suffix.lower() in (".txt", ".md", ".log", ".py"):
                self.notepad(p)
            else:
                messagebox.showinfo("Retro95", "Questo tipo di file non ha ancora un'app interna associata.", parent=win)

        def new_folder():
            name = simpledialog.askstring("Nuova cartella", "Nome della cartella:", parent=win)
            if name:
                try:
                    (current["path"] / name).mkdir()
                    refresh()
                except Exception as e:
                    messagebox.showerror("Retro95", str(e), parent=win)

        def new_text():
            name = simpledialog.askstring("Nuovo file", "Nome del file:", initialvalue="Nuovo documento.txt", parent=win)
            if name:
                if not name.lower().endswith(".txt"): name += ".txt"
                p = current["path"] / name
                if p.exists():
                    messagebox.showerror("Retro95", "Esiste già un file con questo nome.", parent=win)
                    return
                p.write_text("", encoding="utf-8")
                refresh()
                self.notepad(p)

        def delete_item():
            item = selected()
            if not item or item[0] == "up": return
            _, p = item
            if not messagebox.askyesno("Elimina", f"Eliminare '{p.name}' dai file di Retro95?", parent=win): return
            try:
                if p.is_dir():
                    import shutil
                    shutil.rmtree(p)
                else:
                    p.unlink()
                refresh()
            except Exception as e:
                messagebox.showerror("Retro95", str(e), parent=win)

        tk.Button(top, text="Nuova cartella", command=new_folder).pack(side="right", padx=2)
        tk.Button(top, text="Nuovo file", command=new_text).pack(side="right", padx=2)
        tk.Button(top, text="Elimina", command=delete_item).pack(side="right", padx=2)
        listing.bind("<Double-Button-1>", open_selected)
        refresh()

    def browser(self):
        win = self.make_window("Retro95 Internet", "780x560")
        bar = tk.Frame(win, bg=GREY)
        bar.pack(fill="x", padx=6, pady=6)
        address = tk.Entry(bar, font=("Arial", 11))
        address.pack(side="left", fill="x", expand=True, padx=(0,5), ipady=5)
        address.insert(0, "https://example.com")
        go = tk.Button(bar, text="Vai")
        go.pack(side="right")
        page = tk.Text(win, wrap="word", font=("Arial", 10))
        page.pack(fill="both", expand=True, padx=6, pady=(0,6))
        page.insert("end", "Browser interno Retro95\nInserisci un indirizzo e premi Vai.\n\nNota: visualizza il testo delle pagine web; i siti moderni con JavaScript e contenuti complessi potrebbero non funzionare completamente.\n")
        page.config(state="disabled")

        def load():
            url = address.get().strip()
            if not url: return
            if "://" not in url: url = "https://" + url
            address.delete(0, "end"); address.insert(0, url)
            page.config(state="normal"); page.delete("1.0", "end")
            page.insert("end", "Caricamento...\n"); page.config(state="disabled")
            def worker():
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "Retro95Browser/1.0"})
                    with urllib.request.urlopen(req, timeout=12) as response:
                        raw = response.read(2_000_000)
                        charset = response.headers.get_content_charset() or "utf-8"
                    html = raw.decode(charset, errors="replace")
                    parser = TextExtractor(); parser.feed(html)
                    content = parser.text() or "(La pagina non contiene testo leggibile.)"
                    result = f"{url}\n\n{content}"
                except Exception as e:
                    result = f"Impossibile caricare la pagina.\n\nDettagli: {e}\n\nControlla l'indirizzo e la connessione."
                def show():
                    if not win.winfo_exists(): return
                    page.config(state="normal"); page.delete("1.0", "end")
                    page.insert("1.0", result); page.config(state="disabled")
                win.after(0, show)
            threading.Thread(target=worker, daemon=True).start()
        go.config(command=load)
        address.bind("<Return>", lambda e: load())

    def recycle_bin(self):
        win = self.make_window("Cestino - Retro95", "420x260")
        tk.Label(win, text="Il cestino di Retro95 è vuoto.", bg=GREY,
                 font=("MS Sans Serif", 12)).pack(expand=True)

    def about(self):
        messagebox.showinfo("Informazioni su Retro95",
            "Retro95 3.0\nUn ambiente desktop simulato, eseguito come app su Windows.\n"
            "Le app integrate si aprono dentro Retro95.\n"
            "Esplora file gestisce la cartella dati di Retro95, separata dai file di sistema Windows.\n"
            "Non è un sistema operativo autonomo e non sostituisce Windows.")

def main():
    root = tk.Tk()
    Retro95(root)
    root.mainloop()

if __name__ == "__main__":
    main()
