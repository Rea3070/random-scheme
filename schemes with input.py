import os
import random
import shutil
import tkinter as tk
from tkinter import messagebox

# Base directory (where script lives)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# iRacing paint root
IRACING_PAINT_ROOT = os.path.expanduser(r"~\Documents\iRacing\paint")

# Source → Car folder mapping
SOURCE_MAP = {
    "Chevy Camaro ZL1 2022": {
        "source": os.path.join(BASE_DIR, "stockcars chevycamarozl12022"),
        "car": "stockcars chevycamarozl12022"
    },
    "ARCA Chevy 25": {
        "source": os.path.join(BASE_DIR, "stockcars2 arcachevy25"),
        "car": "stockcars2 arcachevy25"
    },
    "NOAPS Chevy": {
        "source": os.path.join(BASE_DIR, "stockcars2 camaro2019"),
        "car": "stockcars2 camaro2019"
    },
    "Trucks": {
        "source": os.path.join(BASE_DIR, "trucks silverado2019"),
        "car": "trucks silverado2019"
    }
}

selected_source = None
selected_car = None

# ---------- Logic ----------
def find_paint_schemes(base_folder, filename):
    matches = []
    for root, dirs, files in os.walk(base_folder):
        if filename in files:
            matches.append(os.path.join(root, filename))
    return matches

def set_source(key):
    global selected_source, selected_car

    data = SOURCE_MAP[key]
    selected_source = data["source"]
    print(selected_source)
    selected_car = data["car"]

    status_var.set(f"Selected: {key}")

def choose_and_copy():

    user_id = id_var.get().strip()
    if not user_id.isdigit():
        messagebox.showerror("Error", "Enter a valid numeric iRacing ID.")
        return

    filename = f"car_num_{user_id}.tga"

    if not selected_source or not os.path.isdir(selected_source):
        messagebox.showerror("Error", "Source folder missing.")
        return

    schemes = find_paint_schemes(selected_source, filename)
    for x in schemes:
        print(x)
    if not schemes:
        messagebox.showerror("Error", "No paint schemes found.")
        return

    chosen = random.choice(schemes)

    # Auto destination
    dest_folder = os.path.join(IRACING_PAINT_ROOT, selected_car)
    os.makedirs(dest_folder, exist_ok=True)

    target_path = os.path.join(dest_folder, filename)

    shutil.copy2(chosen, target_path)

    messagebox.showinfo(
        "Success",
        f"Copied & renamed!\n\nTo:\n{target_path}"
    )

# ---------- GUI ----------
root = tk.Tk()
root.title("iRacing Random Paint Picker")
root.geometry("400x350")

status_var = tk.StringVar()

id_var = tk.StringVar()

# ID input
tk.Label(root, text="Enter iRacing User ID:").pack(pady=5)
tk.Entry(root, textvariable=id_var).pack()

tk.Label(root, text="Select Car Source Pack:").pack(pady=10)

tk.Button(
    root,
    text="Chevy Camaro ZL1 2022",
    width=30,
    height=2,
    command=lambda: set_source("Chevy Camaro ZL1 2022")
).pack(pady=5)

tk.Button(
    root,
    text="ARCA Chevy 25",
    width=30,
    height=2,
    command=lambda: set_source("ARCA Chevy 25")
).pack(pady=5)

tk.Button(
    root,
    text="NOAPS Chevy",
    width=30,
    height=2,
    command=lambda: set_source("NOAPS Chevy")
).pack(pady=5)
tk.Button(
    root,
    text="Trucks",
    width=30,
    height=2,
    command=lambda: set_source("NOAPS Chevy")
).pack(pady=5)

tk.Button(
    root,
    text="Pick Random Paint",
    width=25,
    height=2,
    command=choose_and_copy
).pack(pady=15)

tk.Label(root, textvariable=status_var, fg="green").pack()

root.mainloop()
