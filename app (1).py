import random
import tkinter as tk

# --- Word lists (edit these to change the possible codenames) ---
ADJECTIVES = [
    "Swift", "Silent", "Fierce", "Stealthy", "Brave",
    "Crimson", "Iron", "Shadow", "Midnight", "Arctic",
    "Silver", "Phantom", "Rapid", "Steel", "Lone",
]
NOUNS = [
    "Tiger", "Eagle", "Wolf", "Panther", "Falcon",
    "Viper", "Raven", "Cobra", "Hawk", "Lynx",
    "Spear", "Anvil", "Comet", "Harbor", "Summit",
]

# --- Dark tactical palette ---
BG = "#0B0F14"
PANEL = "#121922"
CYAN = "#22D3EE"
CYAN_HOVER = "#67E8F9"
AMBER = "#F59E0B"
TEXT = "#E5E7EB"
MUTED = "#6B7280"
OUTLINE = "#1F2937"
OUTLINE_HOVER = "#374151"

WIDTH, HEIGHT = 560, 440
HISTORY_LIMIT = 5

history = []


def generate_codename():
    """Return a generated codename string."""
    return f"Operation {random.choice(ADJECTIVES)} {random.choice(NOUNS)}"


def on_generate_click(event=None):
    """Generate a new codename, show it in the window, and print it to the console."""
    codename = generate_codename()
    while history and codename == history[0]:
        codename = generate_codename()
    print(codename)
    codename_var.set(codename.upper())
    codename_label.config(fg=AMBER)
    history.insert(0, codename)
    del history[HISTORY_LIMIT:]
    history_var.set("\n".join(history))


def on_copy_click():
    """Copy the current codename to the clipboard."""
    if not history:
        return
    window.clipboard_clear()
    window.clipboard_append(history[0])
    copy_button.config(text="Copied!")
    window.after(1000, lambda: copy_button.config(text="Copy"))


def make_button(parent, text, command, bg, fg, hover_bg):
    """Build a button from a Label so colors render the same on macOS, Windows, and Linux."""
    button = tk.Label(
        parent, text=text, bg=bg, fg=fg,
        font=("Helvetica", 14, "bold"), padx=24, pady=10, cursor="hand2",
    )
    button.bind("<Button-1>", lambda event: command())
    button.bind("<Enter>", lambda event: button.config(bg=hover_bg))
    button.bind("<Leave>", lambda event: button.config(bg=bg))
    return button


window = tk.Tk()
window.title("Mission Generator \u2014 Codename: Red Dawn")
window.config(background=BG)
window.resizable(False, False)

# Center the window on the screen
window.update_idletasks()
x = (window.winfo_screenwidth() - WIDTH) // 2
y = (window.winfo_screenheight() - HEIGHT) // 3
window.geometry(f"{WIDTH}x{HEIGHT}+{x}+{y}")

# Header
tk.Label(
    window, text="MISSION CODENAME GENERATOR", bg=BG, fg=CYAN,
    font=("Courier", 14, "bold"),
).pack(pady=(28, 2))
tk.Label(
    window, text="CODENAME: RED DAWN", bg=BG, fg=MUTED,
    font=("Courier", 10),
).pack()

# Display panel for the generated codename
panel = tk.Frame(window, bg=PANEL, highlightbackground=OUTLINE, highlightthickness=1)
panel.pack(padx=40, pady=24, fill="x")

codename_var = tk.StringVar(value="Press Generate to get a codename")
codename_label = tk.Label(
    panel, textvariable=codename_var, bg=PANEL, fg=MUTED,
    font=("Courier", 20, "bold"), wraplength=440, justify="center",
)
codename_label.pack(padx=20, pady=36)

# Buttons
button_row = tk.Frame(window, bg=BG)
button_row.pack()
generate_button = make_button(
    button_row, "Generate Codename", on_generate_click, CYAN, BG, CYAN_HOVER
)
generate_button.pack(side="left", padx=8)
copy_button = make_button(button_row, "Copy", on_copy_click, OUTLINE, TEXT, OUTLINE_HOVER)
copy_button.pack(side="left", padx=8)

# Recent codenames
tk.Label(
    window, text="RECENT", bg=BG, fg=MUTED, font=("Courier", 10, "bold"),
).pack(pady=(26, 4))
history_var = tk.StringVar(value="")
tk.Label(
    window, textvariable=history_var, bg=BG, fg=TEXT,
    font=("Courier", 11), justify="center",
).pack()

# Keyboard shortcut: press Enter or Space to generate
window.bind("<Return>", on_generate_click)
window.bind("<space>", on_generate_click)

window.mainloop()
