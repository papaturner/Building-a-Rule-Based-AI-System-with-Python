# Date Night Idea Generator
# A rule-based AI system that suggests a date idea based on the user's
# budget, the weather, and the stage of the relationship.
#
# This file is the GUI / user interface only.
# The AI rules live in rules.py — see that file for the rule base.
# Animations are inspired by a Las Vegas neon marquee.

import math
import random
import tkinter as tk
from tkinter import ttk

from rules import BUDGETS, WEATHERS, STAGES, lookup_idea


# ============================================================
# COLOR PALETTE  (Vegas neon)
# ============================================================
BG_DEEP     = "#0d0221"   # almost-black deep purple (window background)
BG_CARD     = "#1a0b2e"   # card panel
BG_INPUT    = "#2a1259"   # input fields
BG_DIM      = "#1f1240"   # dim color for unlit marquee bulbs

ACCENT_PINK = "#ff006e"   # hot pink — main accent
ACCENT_CYAN = "#00f5ff"   # cyan
ACCENT_GOLD = "#ffb800"   # gold — result text
TEXT_LIGHT  = "#f8f5ff"
TEXT_MUTED  = "#9b86c4"

# Marquee bulb colors — Las Vegas multicolor strip
NEON_PALETTE = [
    "#ff006e",  # hot pink
    "#fff200",  # neon yellow
    "#00f5ff",  # electric cyan
    "#39ff14",  # neon green
    "#ff00ff",  # magenta
    "#ffb800",  # gold
]


# ============================================================
# SHARED STATE
# ============================================================
state = {
    "count": 0,            # ideas generated this session
    "typing_job": None,    # active typewriter after-job
    "title_idx": 0,        # current index into NEON_PALETTE for title
    "spinning": False,     # is the slot machine spin running?
    "alive": True,         # False once the user has closed the window
}


# ============================================================
# GEOMETRY / COLOR HELPERS
# ============================================================
def center_window(win, w, h):
    """Place the window in the middle of the screen."""
    win.update_idletasks()
    x = (win.winfo_screenwidth() - w) // 2
    y = (win.winfo_screenheight() - h) // 2
    win.geometry(f"{w}x{h}+{x}+{y}")


def round_rect(canvas, x1, y1, x2, y2, r=20, **kwargs):
    """Draw a rounded rectangle on a canvas. Returns the polygon id."""
    points = [
        x1 + r, y1,  x2 - r, y1,  x2, y1,
        x2, y1 + r,  x2, y2 - r,  x2, y2,
        x2 - r, y2,  x1 + r, y2,  x1, y2,
        x1, y2 - r,  x1, y1 + r,  x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)


def lerp_color(c1, c2, t):
    """Linear interpolate between two hex colors. t in [0, 1]."""
    r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
    r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
    r = int(r1 + (r2 - r1) * t)
    g = int(g1 + (g2 - g1) * t)
    b = int(b1 + (b2 - b1) * t)
    return f"#{r:02x}{g:02x}{b:02x}"


# ============================================================
# WINDOW SETUP
# ============================================================
window = tk.Tk()
window.title("Date Night Generator")
window.configure(bg=BG_DEEP)
window.resizable(False, False)
center_window(window, 620, 820)


def on_close():
    """Stop animations cleanly before destroying the window."""
    state["alive"] = False
    window.destroy()


window.protocol("WM_DELETE_WINDOW", on_close)


# ----- ttk style for Combobox -----
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Neon.TCombobox",
    fieldbackground=BG_INPUT,
    background=BG_INPUT,
    foreground=TEXT_LIGHT,
    arrowcolor=ACCENT_PINK,
    bordercolor=ACCENT_PINK,
    lightcolor=ACCENT_PINK,
    darkcolor=ACCENT_PINK,
    selectbackground=BG_INPUT,
    selectforeground=TEXT_LIGHT,
    padding=10,
)
style.map(
    "Neon.TCombobox",
    fieldbackground=[("readonly", BG_INPUT)],
    foreground=[("readonly", TEXT_LIGHT)],
    bordercolor=[("focus", ACCENT_CYAN)],
    lightcolor=[("focus", ACCENT_CYAN)],
    darkcolor=[("focus", ACCENT_CYAN)],
)
window.option_add("*TCombobox*Listbox.background", BG_INPUT)
window.option_add("*TCombobox*Listbox.foreground", TEXT_LIGHT)
window.option_add("*TCombobox*Listbox.selectBackground", ACCENT_PINK)
window.option_add("*TCombobox*Listbox.selectForeground", TEXT_LIGHT)
window.option_add("*TCombobox*Listbox.font", ("Segoe UI", 11))


# ============================================================
# HEADER — title with cycling neon color and random flicker
# ============================================================
header = tk.Frame(window, bg=BG_DEEP)
header.pack(fill="x", pady=(22, 4))

tk.Label(
    header,
    text="✦   D A T E   N I G H T   ✦",
    font=("Segoe UI", 10, "bold"),
    fg=ACCENT_CYAN,
    bg=BG_DEEP,
).pack()

title_label = tk.Label(
    header,
    text="GENERATOR",
    font=("Segoe UI Black", 32, "bold"),
    fg=ACCENT_PINK,
    bg=BG_DEEP,
)
title_label.pack(pady=(4, 0))

tk.Label(
    header,
    text="pick your vibe   ·   we'll handle the rest",
    font=("Segoe UI", 10, "italic"),
    fg=TEXT_MUTED,
    bg=BG_DEEP,
).pack(pady=(6, 0))


def cycle_title():
    """Cycle the title color through the neon palette. Occasional flicker."""
    if not state["alive"]:
        return
    state["title_idx"] = (state["title_idx"] + 1) % len(NEON_PALETTE)
    color = NEON_PALETTE[state["title_idx"]]
    title_label.config(fg=color)

    # ~5% chance per cycle: brief flicker (mimics a dodgy neon sign)
    if random.random() < 0.05:
        title_label.after(70,  lambda: title_label.config(fg="#3a1a52"))
        title_label.after(140, lambda: title_label.config(fg=color))

    window.after(750, cycle_title)


cycle_title()


# ============================================================
# TOP MARQUEE — horizontal chase bar of bulbs
# ============================================================
MARQUEE_W = 480
MARQUEE_H = 22
top_marquee = tk.Canvas(
    window, width=MARQUEE_W, height=MARQUEE_H,
    bg=BG_DEEP, highlightthickness=0,
)
top_marquee.pack(pady=(14, 16))

top_bulbs = []
TOP_BULB_COUNT = 24
for i in range(TOP_BULB_COUNT):
    cx = int((i + 0.5) * MARQUEE_W / TOP_BULB_COUNT)
    cy = MARQUEE_H // 2
    bulb = top_marquee.create_oval(cx - 5, cy - 5, cx + 5, cy + 5, fill=BG_DIM, outline="")
    top_bulbs.append(bulb)


def animate_top_marquee(phase=0):
    """Run a chase pattern across the top marquee bar."""
    if not state["alive"]:
        return
    for i, bulb in enumerate(top_bulbs):
        # Light up every 3rd bulb; the lit position shifts each tick.
        if (i - phase) % 3 == 0:
            color = NEON_PALETTE[(i + phase) % len(NEON_PALETTE)]
            top_marquee.itemconfig(bulb, fill=color)
        else:
            top_marquee.itemconfig(bulb, fill=BG_DIM)
    window.after(110, lambda: animate_top_marquee(phase + 1))


animate_top_marquee()


# ============================================================
# CARD PANEL with PERIMETER MARQUEE BULBS
# ============================================================
CARD_W, CARD_H = 500, 380
DOT_MARGIN = 18                              # space around the card for bulbs
CANVAS_W = CARD_W + 2 * DOT_MARGIN
CANVAS_H = CARD_H + 2 * DOT_MARGIN

card_canvas = tk.Canvas(
    window, width=CANVAS_W, height=CANVAS_H,
    bg=BG_DEEP, highlightthickness=0,
)
card_canvas.pack()

# The rounded card panel itself
card_outline = round_rect(
    card_canvas,
    DOT_MARGIN, DOT_MARGIN,
    DOT_MARGIN + CARD_W, DOT_MARGIN + CARD_H,
    r=22, fill=BG_CARD, outline=ACCENT_PINK, width=1,
)


def perimeter_positions(x1, y1, x2, y2, count):
    """Return `count` (x, y) positions evenly spaced around a rectangle."""
    w, h = x2 - x1, y2 - y1
    perim = 2 * (w + h)
    positions = []
    for i in range(count):
        d = (i / count) * perim
        if d < w:
            positions.append((x1 + d, y1))
        elif d < w + h:
            positions.append((x2, y1 + (d - w)))
        elif d < 2 * w + h:
            positions.append((x2 - (d - w - h), y2))
        else:
            positions.append((x1, y2 - (d - 2 * w - h)))
    return positions


# Place bulbs around the card perimeter (slightly outside the rounded rect)
BULB_RADIUS = 4
PERIM_COUNT = 56
perim = perimeter_positions(
    DOT_MARGIN - 6, DOT_MARGIN - 6,
    DOT_MARGIN + CARD_W + 6, DOT_MARGIN + CARD_H + 6,
    PERIM_COUNT,
)
card_bulbs = []
for cx, cy in perim:
    bulb = card_canvas.create_oval(
        cx - BULB_RADIUS, cy - BULB_RADIUS,
        cx + BULB_RADIUS, cy + BULB_RADIUS,
        fill=BG_DIM, outline="",
    )
    card_bulbs.append(bulb)


def animate_card_marquee(phase=0):
    """Run a chase pattern clockwise around the card."""
    if not state["alive"]:
        return
    for i, bulb in enumerate(card_bulbs):
        # Three lit bulbs trailing the wave head — bright at head, dimmer behind.
        offset = (i - phase) % PERIM_COUNT
        if offset == 0:
            color = NEON_PALETTE[(phase // 2) % len(NEON_PALETTE)]
        elif offset == 1:
            color = lerp_color(NEON_PALETTE[(phase // 2) % len(NEON_PALETTE)], BG_DIM, 0.5)
        elif offset == 2:
            color = lerp_color(NEON_PALETTE[(phase // 2) % len(NEON_PALETTE)], BG_DIM, 0.8)
        else:
            # Every 4th bulb stays softly lit (Vegas "always-on" pattern)
            color = NEON_PALETTE[i % len(NEON_PALETTE)] if i % 4 == 0 else BG_DIM
            if i % 4 == 0:
                color = lerp_color(color, BG_DIM, 0.7)
        card_canvas.itemconfig(bulb, fill=color)
    window.after(70, lambda: animate_card_marquee((phase + 1) % PERIM_COUNT))


animate_card_marquee()


# The interactive content lives in a Frame on top of the card canvas
card_inner = tk.Frame(card_canvas, bg=BG_CARD)
card_canvas.create_window(
    CANVAS_W // 2, CANVAS_H // 2,
    window=card_inner,
    width=CARD_W - 50, height=CARD_H - 40,
)


# ============================================================
# DROPDOWN FIELDS
# ============================================================
def add_field(parent, label_text, variable, options):
    """Create one labeled dropdown row inside the card."""
    row = tk.Frame(parent, bg=BG_CARD)
    row.pack(fill="x", pady=(0, 12))

    tk.Label(
        row, text=label_text,
        font=("Segoe UI", 8, "bold"),
        fg=ACCENT_CYAN, bg=BG_CARD, anchor="w",
    ).pack(fill="x", pady=(0, 3))

    combo = ttk.Combobox(
        row, textvariable=variable, values=options,
        state="readonly", style="Neon.TCombobox",
        font=("Segoe UI", 11),
    )
    combo.pack(fill="x", ipady=4)
    return combo


budget_var  = tk.StringVar(value="Low")
weather_var = tk.StringVar(value="Nice")
stage_var   = tk.StringVar(value="New")

add_field(card_inner, "BUDGET",             budget_var,  BUDGETS)
add_field(card_inner, "WEATHER",            weather_var, WEATHERS)
add_field(card_inner, "RELATIONSHIP STAGE", stage_var,   STAGES)


# ============================================================
# CORE BEHAVIOR
# (lookup_idea() lives in rules.py — this file just calls it)
# ============================================================
def show_idea(idea_text):
    """Reveal the idea character-by-character (typewriter animation)."""
    if state["typing_job"] is not None:
        window.after_cancel(state["typing_job"])
        state["typing_job"] = None

    full = f"“{idea_text}”"
    result_var.set("")

    def type_next(i=0):
        result_var.set(full[:i])
        if i < len(full):
            state["typing_job"] = window.after(18, type_next, i + 1)
        else:
            state["typing_job"] = None

    type_next()


def flash_card_border():
    """Briefly flash the card outline bright yellow, then back to pink."""
    card_canvas.itemconfig(card_outline, outline=ACCENT_GOLD, width=3)
    window.after(120, lambda: card_canvas.itemconfig(card_outline, outline=ACCENT_CYAN,  width=2))
    window.after(240, lambda: card_canvas.itemconfig(card_outline, outline=ACCENT_PINK,  width=1))


def generate_idea():
    """Generate from the user's current dropdown choices."""
    idea = lookup_idea(budget_var.get(), weather_var.get(), stage_var.get())
    state["count"] += 1
    counter_var.set(f"ideas generated this session  ·  {state['count']:02d}")
    flash_card_border()
    show_idea(idea)


def surprise_me():
    """Slot-machine: rapidly cycle every dropdown, ease out, then generate."""
    if state["spinning"]:
        return  # ignore clicks while a spin is in progress
    state["spinning"] = True

    SPINS = 18
    def do_spin(i=0):
        if i < SPINS:
            budget_var.set(random.choice(BUDGETS))
            weather_var.set(random.choice(WEATHERS))
            stage_var.set(random.choice(STAGES))
            # ease-out: each frame waits a bit longer than the last
            delay = int(35 + 8 * i + (i ** 2) * 0.3)
            window.after(delay, lambda: do_spin(i + 1))
        else:
            state["spinning"] = False
            generate_idea()
    do_spin()


# ============================================================
# BUTTON ROW
# ============================================================
btn_row = tk.Frame(card_inner, bg=BG_CARD)
btn_row.pack(fill="x", pady=(6, 0))


def make_button(parent, text, command, primary=True):
    """Create a styled button with a hover swap effect."""
    if primary:
        bg, fg, hover_bg, hover_fg = ACCENT_PINK, TEXT_LIGHT, ACCENT_CYAN, BG_DEEP
    else:
        bg, fg, hover_bg, hover_fg = BG_INPUT, ACCENT_CYAN, ACCENT_CYAN, BG_DEEP

    b = tk.Button(
        parent, text=text,
        font=("Segoe UI", 10, "bold"),
        command=command,
        bg=bg, fg=fg,
        activebackground=hover_bg, activeforeground=hover_fg,
        relief="flat", bd=0,
        padx=14, pady=10,
        cursor="hand2",
    )
    b.bind("<Enter>", lambda _e: b.config(bg=hover_bg, fg=hover_fg))
    b.bind("<Leave>", lambda _e: b.config(bg=bg, fg=fg))
    return b


make_button(btn_row, "GENERATE  →",    generate_idea, primary=True ).pack(side="left", expand=True, fill="x", padx=(0, 6))
make_button(btn_row, "✦  SURPRISE ME", surprise_me,   primary=False).pack(side="left", expand=True, fill="x", padx=(6, 0))


# ============================================================
# BOTTOM MARQUEE — second chase bar going the OTHER direction
# ============================================================
bottom_marquee = tk.Canvas(
    window, width=MARQUEE_W, height=MARQUEE_H,
    bg=BG_DEEP, highlightthickness=0,
)
bottom_marquee.pack(pady=(16, 6))

bottom_bulbs = []
for i in range(TOP_BULB_COUNT):
    cx = int((i + 0.5) * MARQUEE_W / TOP_BULB_COUNT)
    cy = MARQUEE_H // 2
    bulb = bottom_marquee.create_oval(cx - 5, cy - 5, cx + 5, cy + 5, fill=BG_DIM, outline="")
    bottom_bulbs.append(bulb)


def animate_bottom_marquee(phase=0):
    """Run a chase the opposite direction — counterpart to the top bar."""
    if not state["alive"]:
        return
    for i, bulb in enumerate(bottom_bulbs):
        if (i + phase) % 3 == 0:
            color = NEON_PALETTE[(-i + phase) % len(NEON_PALETTE)]
            bottom_marquee.itemconfig(bulb, fill=color)
        else:
            bottom_marquee.itemconfig(bulb, fill=BG_DIM)
    window.after(110, lambda: animate_bottom_marquee(phase + 1))


animate_bottom_marquee()


# ============================================================
# RESULT AREA  — gold text with a subtle pulsing glow
# ============================================================
result_var = tk.StringVar(value="your date idea will appear here...")
result_label = tk.Label(
    window, textvariable=result_var,
    font=("Georgia", 13, "italic"),
    wraplength=520, justify="center",
    fg=ACCENT_GOLD, bg=BG_DEEP,
)
result_label.pack(pady=(6, 4), padx=30)


def pulse_result(step=0):
    """Breathe the result text color between gold and a warm pink."""
    if not state["alive"]:
        return
    t = (math.sin(step / 60 * 2 * math.pi) + 1) / 2
    result_label.config(fg=lerp_color(ACCENT_GOLD, ACCENT_PINK, t * 0.4))
    window.after(60, lambda: pulse_result(step + 1))


pulse_result()


counter_var = tk.StringVar(value="ideas generated this session  ·  00")
tk.Label(
    window, textvariable=counter_var,
    font=("Segoe UI", 8),
    fg=TEXT_MUTED, bg=BG_DEEP,
).pack(pady=(8, 0))


# ============================================================
# FOOTER
# ============================================================
tk.Label(
    window,
    text="♡   crafted with rule-based logic   ♡",
    font=("Segoe UI", 8),
    fg=TEXT_MUTED, bg=BG_DEEP,
).pack(side="bottom", pady=10)


# ============================================================
# KEYBOARD SHORTCUTS
# ============================================================
window.bind("<Return>", lambda _e: generate_idea())   # Enter -> generate
window.bind("<space>",  lambda _e: surprise_me())     # Space -> surprise
window.bind("<Escape>", lambda _e: on_close())        # Esc   -> quit


window.mainloop()
