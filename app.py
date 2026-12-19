import tkinter as tk
import random

adjectives = ["Swift", "Silent", "Fierce", "Stealthy", "Brave"]
nouns = ["Tiger", "Eagle", "Wolf", "Panther", "Falcon"]


def generate_codename():
    """Return a generated codename string."""
    return f"Operation {random.choice(adjectives)} {random.choice(nouns)}"


def on_generate_click():
    """Button callback: generate and display the codename in the label and console."""
    codename = generate_codename()
    print(codename)
    codename_var.set(codename)


window = tk.Tk()
window.title("Mission Generator — Codename: Red Dawn")
window.config(background="#77DD77")

# Label to display the generated codename
codename_var = tk.StringVar(value="Click the button to generate a codename")
codename_label = tk.Label(window, textvariable=codename_var, bg="#77DD77", fg="#970000",
                          font=("Arial", 20, "bold"))
codename_label.pack(pady=(20, 10))


# Button to trigger generation
generate_button = tk.Button(window, text="Generate Codename", command=on_generate_click,
                            bg="#FFF6F6", fg="#000000", font=("Arial", 19, "bold"))
generate_button.pack(pady=20)

window.mainloop()
