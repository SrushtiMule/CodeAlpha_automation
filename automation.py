# --------------------------------
# Task Automation with Python Scripts
# Move all JPG files from one folder to another
# ---------------------------------------------------

import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox


# --------- Automation Logic ---------
def move_images():
    source_folder = filedialog.askdirectory(title="Select Source Folder")
    if not source_folder:
        return

    destination_folder = filedialog.askdirectory(title="Select Destination Folder")
    if not destination_folder:
        return

    count = 0

    for file in os.listdir(source_folder):
        if file.lower().endswith(".jpg"):
            src_path = os.path.join(source_folder, file)
            dest_path = os.path.join(destination_folder, file)
            shutil.move(src_path, dest_path)
            count += 1

    messagebox.showinfo(
        "Success ✅",
        f"{count} JPG images moved successfully!"
    )


# --------- UI Window ---------
root = tk.Tk()
root.title("📁 File Automation Tool - CodeAlpha")
root.geometry("500x400")
root.resizable(False, False)
root.configure(bg="#e3f2fd")

# --------- Title ---------
title = tk.Label(
    root,
    text="Task Automation Tool",
    font=("Helvetica", 20, "bold"),
    bg="#e3f2fd",
    fg="#0d47a1"
)
title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Move JPG Images Automatically",
    font=("Arial", 12),
    bg="#e3f2fd",
    fg="#333"
)
subtitle.pack(pady=5)

# --------- Button ---------
btn = tk.Button(
    root,
    text="Select Folder & Start Automation 🚀",
    font=("Arial", 12, "bold"),
    bg="#4caf50",
    fg="white",
    padx=20,
    pady=10,
    command=move_images
)
btn.pack(pady=50)

# --------- Footer ---------
footer = tk.Label(
    root,
    text="CodeAlpha Internship | Task 3",
    font=("Arial", 10),
    bg="#e3f2fd",
    fg="#555"
)
footer.pack(side="bottom", pady=15)

root.mainloop()