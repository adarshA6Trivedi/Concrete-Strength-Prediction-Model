import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import pickle

# ----------------- Load Model ----------------- #
model = pickle.load(open("model.pkl", "rb"))

# ----------------- Predict ----------------- #
def predict_strength():
    try:
        values = [
            entry_cement.get(),
            entry_blastFurnace.get(),
            entry_flyAsh.get(),
            entry_water.get(),
            entry_superplasticizer.get(),
            entry_courseAggregate.get(),
            entry_fineaggregate.get(),
            entry_age.get()
        ]

        if any(v.strip() == "" for v in values):
            messagebox.showerror("Error", "Please fill all fields!")
            return

        nums = list(map(float, values))
        prediction = model.predict(np.array(nums).reshape(1, -1))
        strength_value = float(prediction[0])

        strength_value_label.config(text=f"{strength_value:.2f} MPa 💪")

    except:
        messagebox.showerror("Error", "Invalid input!")

# ----------------- Reset ----------------- #
def reset_fields():
    for e in all_entries:
        e.delete(0, tk.END)
        e.config(bg="white")

    entry_age.delete(0, tk.END)
    strength_value_label.config(text="--")

# ----------------- GUI ----------------- #
root = tk.Tk()
root.title("Concrete Strength Prediction System")
root.geometry("1200x700")

# 🎨 MULTI-COLOR BACKGROUND
BG1 = "#eef2f7"
BG2 = "#e0e7ff"
BG3 = "#fdf4ff"

root.configure(bg=BG1)

style = ttk.Style()
style.theme_use("clam")

# Colors
PRIMARY = "#2563eb"
SECONDARY = "#7c3aed"
ACCENT = "#06b6d4"
SUCCESS = "#10b981"
CARD = "#ffffff"
TEXT = "#111827"
SUBTEXT = "#6b7280"

# Styles
style.configure("Card.TFrame", background=CARD, relief="solid", borderwidth=1)
style.configure("ResultCard.TFrame", background="#f8fafc", relief="solid", borderwidth=1)

style.configure("Header.TLabel",
                font=("Segoe UI", 30, "bold"),
                foreground=TEXT,
                background=BG1)

style.configure("SubHeader.TLabel",
                font=("Segoe UI", 12),
                foreground=SUBTEXT,
                background=BG1)

style.configure("FieldLabel.TLabel",
                font=("Segoe UI Semibold", 15),
                background=CARD)

style.configure("UnitLabel.TLabel",
                font=("Segoe UI", 12),
                foreground=SUBTEXT,
                background=CARD)

style.configure("Accent.TButton",
                font=("Segoe UI Semibold", 15),
                foreground="white",
                background=PRIMARY,
                padding=12)

style.configure("Secondary.TButton",
                font=("Segoe UI Semibold", 15),
                padding=12)

style.configure("ResultValue.TLabel",
                font=("Segoe UI Black", 34),
                foreground=SUCCESS,
                background="#f8fafc")

# Header
header_frame = ttk.Frame(root, style="Card.TFrame", padding=(30, 20))
header_frame.pack(fill="x", padx=25, pady=(20, 10))

ttk.Label(header_frame,
          text="Concrete Strength Prediction System",
          style="Header.TLabel").grid(row=0, column=0, sticky="w")

ttk.Label(header_frame,
          text="Machine Learning based prediction using mix proportions and curing age",
          style="SubHeader.TLabel").grid(row=1, column=0, sticky="w", pady=(5, 0))

# Content
content_frame = ttk.Frame(root, style="Card.TFrame", padding=(30, 25))
content_frame.pack(fill="both", expand=True, padx=25, pady=(0, 20))

content_frame.columnconfigure(0, weight=3)
content_frame.columnconfigure(1, weight=2)

# Input Card
input_card = ttk.Frame(content_frame, style="Card.TFrame", padding=(25, 25))
input_card.grid(row=0, column=0, sticky="nsew", padx=(0, 20))

for i in range(3):
    input_card.columnconfigure(i, weight=1)

# -------- FIELD FUNCTION -------- #
def add_field(row, col, label):
    ttk.Label(input_card, text=label, style="FieldLabel.TLabel").grid(row=row, column=col, sticky="w")

    entry = tk.Entry(input_card, font=("Segoe UI", 13), relief="solid", bd=1)
    entry.grid(row=row+1, column=col, sticky="ew", ipady=6, pady=3)

    # 🔵 Focus
    def on_focus(e):
        e.widget.config(bg="#e0f2fe")

    # 🔴 Empty
    def on_leave(e):
        if e.widget.get().strip() == "":
            e.widget.config(bg="#fecaca")
        else:
            e.widget.config(bg="white")

    entry.bind("<FocusIn>", on_focus)
    entry.bind("<FocusOut>", on_leave)

    ttk.Label(input_card, text="kg/m³", style="UnitLabel.TLabel").grid(row=row+2, column=col, sticky="w", pady=(0, 14))
    return entry

# Hindi Labels
entry_cement = add_field(0, 0, "सीमेंट")
entry_blastFurnace = add_field(0, 1, "भट्ठी राख")
entry_flyAsh = add_field(0, 2, "फ्लाई ऐश")

entry_water = add_field(3, 0, "पानी")
entry_superplasticizer = add_field(3, 1, "केमिकल")
entry_courseAggregate = add_field(3, 2, "बड़े पत्थर")

# Fine Aggregate
ttk.Label(input_card, text="मौरम / रेत", style="FieldLabel.TLabel").grid(row=6, column=0, sticky="w")
entry_fineaggregate = tk.Entry(input_card, font=("Segoe UI", 13), relief="solid", bd=1)
entry_fineaggregate.grid(row=7, column=0, sticky="ew", ipady=6)

# Age
ttk.Label(input_card, text="दिन", style="FieldLabel.TLabel").grid(row=6, column=2, sticky="w")
entry_age = tk.Entry(input_card, font=("Segoe UI", 13), relief="solid", bd=1)
entry_age.grid(row=7, column=2, sticky="ew", ipady=6)

# Apply same validation
for e in [entry_fineaggregate, entry_age]:
    e.bind("<FocusIn>", lambda ev: ev.widget.config(bg="#e0f2fe"))
    e.bind("<FocusOut>", lambda ev: ev.widget.config(bg="#fecaca" if ev.widget.get().strip()=="" else "white"))

# Buttons
btn_frame = ttk.Frame(input_card)
btn_frame.grid(row=9, column=0, columnspan=3, pady=20, sticky="ew")

ttk.Button(btn_frame, text="Predict Strength",
           style="Accent.TButton",
           command=predict_strength).pack(side="left", expand=True, fill="x", padx=5)

ttk.Button(btn_frame, text="Reset",
           style="Secondary.TButton",
           command=reset_fields).pack(side="left", expand=True, fill="x", padx=5)

# Result Card
result_card = ttk.Frame(content_frame, style="ResultCard.TFrame", padding=(25, 25))
result_card.grid(row=0, column=1, sticky="nsew")

ttk.Label(result_card,
          text="Predicted Concrete Strength",
          font=("Segoe UI", 18, "bold"),
          background="#f8fafc").pack(anchor="w")

strength_value_label = ttk.Label(result_card, text="--", style="ResultValue.TLabel")
strength_value_label.pack(pady=40)

ttk.Label(result_card,
          text="Units: MPa\nHigher value indicates stronger concrete.",
          style="UnitLabel.TLabel").pack(anchor="w")

# Entry list
all_entries = [
    entry_cement, entry_blastFurnace, entry_flyAsh,
    entry_water, entry_superplasticizer,
    entry_courseAggregate, entry_fineaggregate
]

root.mainloop()
