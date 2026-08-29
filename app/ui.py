import tkinter as tk
from tkinter import ttk

from .stopwatch import Stopwatch


class StopwatchUI:
    BG = "#0f172a"
    CARD = "#111827"
    BORDER = "#1e293b"
    TEXT = "#f8fafc"
    MUTED = "#64748b"
    PRIMARY = "#0ea5e9"

    def __init__(self, root):
        self.root = root
        self.stopwatch = Stopwatch()

        self.root.title("Chronos")
        self.root.geometry("620x720")
        self.root.minsize(520, 650)
        self.root.configure(bg=self.BG)

        self._setup_style()
        self._build_interface()
        self._bind_shortcuts()

        self._update_display()

    def _setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=self.CARD,
            fieldbackground=self.CARD,
            foreground=self.TEXT,
            borderwidth=0,
            rowheight=40,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background=self.BORDER,
            foreground=self.MUTED,
            borderwidth=0,
            font=("Segoe UI", 9, "bold")
        )

    def _build_interface(self):
        self.container = tk.Frame(
            self.root,
            bg=self.BG
        )

        self.container.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=35
        )

        self._create_header()
        self._create_display()
        self._create_controls()
        self._create_laps()

    def _create_header(self):
        header = tk.Frame(
            self.container,
            bg=self.BG
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text="CHRONOS",
            font=("Segoe UI", 18, "bold"),
            fg=self.PRIMARY,
            bg=self.BG
        ).pack(side="left")

        tk.Label(
            header,
            text="STOPWATCH",
            font=("Segoe UI", 9),
            fg=self.MUTED,
            bg=self.BG
        ).pack(
            side="left",
            padx=10,
            pady=(6, 0)
        )

    def _create_display(self):
        self.display_card = tk.Frame(
            self.container,
            bg=self.CARD,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )

        self.display_card.pack(
            fill="x",
            pady=(35, 20)
        )

        tk.Label(
            self.display_card,
            text="TEMPO DECORRIDO",
            font=("Segoe UI", 9, "bold"),
            fg=self.MUTED,
            bg=self.CARD
        ).pack(pady=(30, 8))

        self.display = tk.Label(
            self.display_card,
            text="00:00:00.00",
            font=("Consolas", 42, "bold"),
            fg=self.TEXT,
            bg=self.CARD
        )

        self.display.pack(pady=(0, 30))

    def _create_controls(self):
        controls = tk.Frame(
            self.container,
            bg=self.BG
        )

        controls.pack(fill="x")

        self.start_button = self._button(
            controls,
            "▶  INICIAR",
            self._toggle
        )

        self.start_button.pack(
            side="left",
            expand=True,
            fill="x",
            padx=(0, 5)
        )

        pause_button = self._button(
            controls,
            "Ⅱ  PAUSAR",
            self.stopwatch.pause
        )

        pause_button.pack(
            side="left",
            expand=True,
            fill="x",
            padx=5
        )

        reset_button = self._button(
            controls,
            "↻  ZERAR",
            self._reset
        )

        reset_button.pack(
            side="left",
            expand=True,
            fill="x",
            padx=(5, 0)
        )

    def _create_laps(self):
        title = tk.Frame(
            self.container,
            bg=self.BG
        )

        title.pack(
            fill="x",
            pady=(35, 10)
        )

        tk.Label(
            title,
            text="VOLTAS",
            font=("Segoe UI", 11, "bold"),
            fg=self.TEXT,
            bg=self.BG
        ).pack(side="left")

        self.lap_count = tk.Label(
            title,
            text="0 voltas",
            font=("Segoe UI", 9),
            fg=self.MUTED,
            bg=self.BG
        )

        self.lap_count.pack(side="right")

        self.laps = ttk.Treeview(
            self.container,
            columns=("lap", "time"),
            show="headings"
        )

        self.laps.heading("lap", text="VOLTA")
        self.laps.heading("time", text="TEMPO")

        self.laps.column(
            "lap",
            anchor="center",
            width=100
        )

        self.laps.column(
            "time",
            anchor="center",
            width=200
        )

        self.laps.pack(
            fill="both",
            expand=True
        )

        tk.Button(
            self.container,
            text="🏁  REGISTRAR VOLTA",
            command=self._add_lap,
            font=("Segoe UI", 10, "bold"),
            fg=self.PRIMARY,
            bg=self.BG,
            activebackground=self.BORDER,
            activeforeground=self.PRIMARY,
            relief="flat",
            bd=0,
            cursor="hand2",
            pady=12
        ).pack(fill="x")

    def _button(self, parent, text, command):
        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 10, "bold"),
            fg=self.TEXT,
            bg=self.BORDER,
            activebackground="#334155",
            activeforeground=self.TEXT,
            relief="flat",
            bd=0,
            cursor="hand2",
            pady=14
        )

    def _toggle(self):
        if self.stopwatch.running:
            self.stopwatch.pause()
            self.start_button.config(text="▶  CONTINUAR")
        else:
            self.stopwatch.start()
            self.start_button.config(text="Ⅱ  PAUSAR")

    def _reset(self):
        self.stopwatch.reset()

        for item in self.laps.get_children():
            self.laps.delete(item)

        self.lap_count.config(text="0 voltas")
        self.start_button.config(text="▶  INICIAR")

    def _add_lap(self):
        if not self.stopwatch.running:
            return

        count = len(self.laps.get_children()) + 1
        elapsed = self.stopwatch.get_time()

        self.laps.insert(
            "",
            0,
            values=(
                f"Volta {count}",
                self._format_time(elapsed)
            )
        )

        self.lap_count.config(
            text=f"{count} volta" + ("s" if count != 1 else "")
        )

    def _update_display(self):
        elapsed = self.stopwatch.get_time()

        self.display.config(
            text=self._format_time(elapsed)
        )

        self.root.after(
            30,
            self._update_display
        )

    @staticmethod
    def _format_time(seconds):
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        centiseconds = int((seconds * 100) % 100)

        return (
            f"{hours:02d}:"
            f"{minutes:02d}:"
            f"{secs:02d}."
            f"{centiseconds:02d}"
        )

    def _bind_shortcuts(self):
        self.root.bind(
            "<space>",
            lambda event: self._toggle()
        )

        self.root.bind(
            "<r>",
            lambda event: self._reset()
        )

        self.root.bind(
            "<l>",
            lambda event: self._add_lap()
        )
