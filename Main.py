import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import pickle

# ----------------- Load Model ----------------- #
try:
    model = pickle.load(open("model.pkl", "rb"))
except Exception as e:
    raise RuntimeError(f"Error loading model.pkl: {e}")


# ----------------- Predict / Reset ----------------- #
def predict_strength():
    try:
        cement = float(entry_cement.get())
        blastFurnace = float(entry_blastFurnace.get())
        flyAsh = float(entry_flyAsh.get())
        water = float(entry_water.get())
        superplasticizer = float(entry_superplasticizer.get())
        courseAggregate = float(entry_courseAggregate.get())
        fineaggregate = float(entry_fineaggregate.get())
        age = float(entry_age.get())

        features = np.array(
            [cement, blastFurnace, flyAsh, water,
             superplasticizer, courseAggregate, fineaggregate, age]
        ).reshape(1, -1)

        prediction = model.predict(features)
        strength_value = float(prediction[0])

        strength_value_label.config(text=f"{strength_value:.2f} MPa")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values only.")
    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")


def reset_fields():
    for e in all_entries:
        e.delete(0, tk.END)
        e.insert(0, "0.00")
    entry_age.delete(0, tk.END)
    entry_age.insert(0, "28")
    strength_value_label.config(text="--")


# ----------------- GUI SETUP ----------------- #
root = tk.Tk()
root.title("Concrete Strength Prediction System")

# auto maximize

root.geometry("1200x700")
root.minsize(900, 600)

# Light bg
root.configure(bg="#e5e7eb")

style = ttk.Style()
style.theme_use("clam")

# ---- COLORS (RGB vibes but soft) ----
BLUE = "#2563eb"
PURPLE = "#7c3aed"
TEAL = "#14b8a6"
PINK = "#ec4899"

# Cards
style.configure("Card.TFrame", background="#ffffff", relief="flat")
style.configure("ResultCard.TFrame", background="#f9fafb", relief="flat")

# Headers
style.configure(
    "Header.TLabel",
    font=("Segoe UI", 30, "bold"),
    foreground="#111827",
    background="#e5e7eb"
)
style.configure(
    "SubHeader.TLabel",
    font=("Segoe UI", 12),
    foreground="#4b5563",
    background="#e5e7eb"
)

# Field labels / units
style.configure(
    "FieldLabel.TLabel",
    font=("Segoe UI Semibold", 15),
    foreground="#111827",
    background="#ffffff"
)
style.configure(
    "UnitLabel.TLabel",
    font=("Segoe UI", 12),
    foreground="#6b7280",
    background="#ffffff"
)

# Big entry
style.configure(
    "Big.TEntry",
    font=("Segoe UI", 14),
    fieldbackground="#f9fafb",
    foreground="#111827",
    borderwidth=1,
    relief="solid"
)
style.map(
    "Big.TEntry",
    fieldbackground=[("focus", "#ffffff")],
    bordercolor=[("focus", BLUE)]
)

# Buttons – RGB look
style.configure(
    "Accent.TButton",
    font=("Segoe UI Semibold", 15),
    foreground="white",
    background=BLUE,
    padding=12
)
style.map(
    "Accent.TButton",
    background=[("active", "#1d4ed8"), ("pressed", "#1e40af")]
)

style.configure(
    "Secondary.TButton",
    font=("Segoe UI Semibold", 15),
    foreground="#111827",
    background="#e5e7eb",
    padding=12
)
style.map(
    "Secondary.TButton",
    background=[("active", "#d1d5db"), ("pressed", "#9ca3af")]
)

# Result styles
style.configure(
    "ResultTitle.TLabel",
    font=("Segoe UI Semibold", 22),
    foreground="#111827",
    background="#f9fafb"
)
style.configure(
    "ResultValue.TLabel",
    font=("Segoe UI Black", 34),
    foreground=TEAL,          # greenish-teal
    background="#f9fafb"
)
style.configure(
    "ResultNote.TLabel",
    font=("Segoe UI", 11),
    foreground="#6b7280",
    background="#f9fafb"
)

# ----------------- Layout ----------------- #
# Header
header_frame = ttk.Frame(root, style="Card.TFrame", padding=(30, 20))
header_frame.pack(fill="x", padx=25, pady=(20, 10))

title_label = ttk.Label(
    header_frame,
    text="Concrete Strength Prediction System",
    style="Header.TLabel"
)
title_label.grid(row=0, column=0, sticky="w")

subtitle_label = ttk.Label(
    header_frame,
    text="Machine Learning based prediction using mix proportions and curing age",
    style="SubHeader.TLabel"
)
subtitle_label.grid(row=1, column=0, sticky="w", pady=(5, 0))

# RGB accent line under header (blue → purple → pink blocks)
rgb_line = tk.Frame(header_frame, bg="#e5e7eb")
rgb_line.grid(row=2, column=0, sticky="we", pady=(12, 0))
for c, color in enumerate((BLUE, PURPLE, PINK)):
    tk.Frame(rgb_line, bg=color, height=3, width=120).grid(
        row=0, column=c, sticky="w", padx=(0 if c == 0 else 4, 0)
    )

# Main content
content_frame = ttk.Frame(root, style="Card.TFrame", padding=(30, 25))
content_frame.pack(fill="both", expand=True, padx=25, pady=(0, 20))

content_frame.columnconfigure(0, weight=3)
content_frame.columnconfigure(1, weight=2)

# Input card
input_card_outer = tk.Frame(content_frame, bg="#e5e7eb")
input_card_outer.grid(row=0, column=0, sticky="nsew", padx=(0, 20))
# RGB border on left side of input card
tk.Frame(input_card_outer, bg=BLUE, width=4).pack(side="left", fill="y")
input_card = ttk.Frame(input_card_outer, style="Card.TFrame", padding=(25, 25))
input_card.pack(side="left", fill="both", expand=True)

for i in range(3):
    input_card.columnconfigure(i, weight=1)


def add_field(row, col, label_text, unit_text=None, default="0.00"):
    lbl = ttk.Label(input_card, text=label_text, style="FieldLabel.TLabel")
    lbl.grid(row=row, column=col, sticky="w", pady=(5, 0))
    entry = ttk.Entry(input_card, style="Big.TEntry")
    entry.grid(row=row+1, column=col, sticky="ew", pady=(3, 3), ipady=6)
    entry.insert(0, default)
    if unit_text:
        unit_lbl = ttk.Label(input_card, text=unit_text, style="UnitLabel.TLabel")
        unit_lbl.grid(row=row+2, column=col, sticky="w", pady=(0, 14))
    else:
        spacer = ttk.Label(input_card, text="", style="UnitLabel.TLabel")
        spacer.grid(row=row+2, column=col, sticky="w", pady=(0, 14))
    return entry


# Row 0–2
entry_cement = add_field(0, 0, "Cement", "kg/m³")
entry_blastFurnace = add_field(0, 1, "Blast Furnace Slag", "kg/m³")
entry_flyAsh = add_field(0, 2, "Fly Ash", "kg/m³")

# Row 3–5
entry_water = add_field(3, 0, "Water", "kg/m³")
entry_superplasticizer = add_field(3, 1, "Superplasticizer", "kg/m³")
entry_courseAggregate = add_field(3, 2, "Coarse Aggregate", "kg/m³")

# Row 6–8
lbl_fine = ttk.Label(input_card, text="Fine Aggregate", style="FieldLabel.TLabel")
lbl_fine.grid(row=6, column=0, columnspan=2, sticky="w", pady=(5, 0))

entry_fineaggregate = ttk.Entry(input_card, style="Big.TEntry")
entry_fineaggregate.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(3, 3), ipady=6)
entry_fineaggregate.insert(0, "0.00")

lbl_fine_unit = ttk.Label(input_card, text="kg/m³", style="UnitLabel.TLabel")
lbl_fine_unit.grid(row=8, column=0, columnspan=2, sticky="w", pady=(0, 14))

lbl_age = ttk.Label(input_card, text="Age", style="FieldLabel.TLabel")
lbl_age.grid(row=6, column=2, sticky="w", pady=(5, 0))

entry_age = ttk.Entry(input_card, style="Big.TEntry")
entry_age.grid(row=7, column=2, sticky="ew", pady=(3, 3), ipady=6)
entry_age.insert(0, "28")

lbl_age_unit = ttk.Label(input_card, text="days", style="UnitLabel.TLabel")
lbl_age_unit.grid(row=8, column=2, sticky="w", pady=(0, 14))

# Buttons
button_frame = ttk.Frame(input_card, style="Card.TFrame")
button_frame.grid(row=9, column=0, columnspan=3, pady=(20, 0), sticky="ew")
button_frame.columnconfigure(0, weight=1)
button_frame.columnconfigure(1, weight=1)

predict_btn = ttk.Button(
    button_frame,
    text="Predict Strength",
    style="Accent.TButton",
    command=predict_strength
)
predict_btn.grid(row=0, column=0, sticky="ew", padx=(0, 10))

reset_btn = ttk.Button(
    button_frame,
    text="Reset",
    style="Secondary.TButton",
    command=reset_fields
)
reset_btn.grid(row=0, column=1, sticky="ew", padx=(10, 0))

# Result card
result_outer = tk.Frame(content_frame, bg="#e5e7eb")
result_outer.grid(row=0, column=1, sticky="nsew")
# RGB top border
tk.Frame(result_outer, bg=PURPLE, height=4).pack(side="top", fill="x")
result_card = ttk.Frame(result_outer, style="ResultCard.TFrame", padding=(25, 25))
result_card.pack(fill="both", expand=True)

result_title = ttk.Label(
    result_card,
    text="Predicted Concrete Strength",
    style="ResultTitle.TLabel"
)
result_title.pack(anchor="w", pady=(0, 12))

accent_line = tk.Frame(result_card, bg=BLUE, height=3)
accent_line.pack(fill="x", pady=(0, 18))

strength_value_label = ttk.Label(
    result_card,
    text="--",
    style="ResultValue.TLabel"
)
strength_value_label.pack(anchor="center", pady=(10, 20))

# small rgb dots under value
dots_frame = tk.Frame(result_card, bg="#f9fafb")
dots_frame.pack(pady=(0, 15))
for color in (BLUE, TEAL, PINK):
    tk.Frame(dots_frame, bg=color, width=12, height=12).pack(
        side="left", padx=4
    )

result_note = ttk.Label(
    result_card,
    text="Units: Megapascal (MPa)\nHigher value indicates stronger concrete.",
    style="ResultNote.TLabel",
    justify="left"
)
result_note.pack(anchor="w", pady=(10, 0))

# entries for reset
all_entries = [
    entry_cement,
    entry_blastFurnace,
    entry_flyAsh,
    entry_water,
    entry_superplasticizer,
    entry_courseAggregate,
    entry_fineaggregate,
]

root.mainloop()
