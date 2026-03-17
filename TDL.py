import os
import tkinter as tk

BG = "#0D3461"

FILE_PATH = os.path.join(os.path.expanduser("~"), "Documents", "tasks.txt")

def load_tasks():
    tasks = []
    try:
        with open(FILE_PATH, "r") as file:
            tasks = [line.strip() for line in file]
    except FileNotFoundError:
        pass
    return tasks

def save_tasks():
    with open(FILE_PATH, "w") as file:
        for entry, _ in entries:
            text = entry.get().strip()
            if text:
                file.write(text + "\n")

def update_numbers():
    for i, (entry, label) in enumerate(entries, start=1):
        label.config(text=f"{i}.")

def add_task(text=""):
    row = tk.Frame(tasks_frame, bg= BG)
    row.pack(fill="x", pady=0)

    number_label = tk.Label(
        row,
        text="1. ",
        font=("Arial", 24),
        bg=BG,
        fg="white",
        width=3,
        anchor="e"
    )
    number_label.pack(side="left", padx=(5, 5))

    entry = tk.Entry(
        row, 
        width=25, 
        font=("Arial", 24),
        bg= BG,
        fg="white",
        insertbackground="white",
        bd=0,
        highlightthickness=0
    )

    entry.insert(0, text)
    entry.pack(side="left", fill="x", expand=True, padx=5, ipady=6)

    delete_btn = tk.Button(
        row,
        text="✖",
        fg="red",
        bg="#1e1e1e",
        activebackground="#cc0000",
        font=("Arial", 12),
        bd=0,
        highlightthickness=0,
        command=lambda: delete_task(row, entry)
    )
    delete_btn.pack(side="right", padx=5)

    entries.append((entry, number_label))

    entry.bind("<KeyRelease>", lambda e: save_tasks())

    update_numbers()

def delete_task(row, entry):
    for item in entries:
        if item[0] == entry:
            entries.remove(item)
            break
    row.destroy()
    update_numbers()
    save_tasks()

def add_button_clicked():
    add_task()
    save_tasks()


# --- GUI --- #
root = tk.Tk()
root.title("To-Do List")
root.geometry("1920x1080")
root.configure(bg="#0D3461")

title = tk.Label(
    root, 
    text="To-Do List", 
    font=("Arial", 96, "bold"),
    bg="#0D3461",
    fg="white",
)
title.pack(pady=(10, 0))

underline = tk.Frame(root, bg="#1e1e1e", height=7, width=1280)
underline.pack(pady=(0, 5))

tasks_frame = tk.Frame(root, bg="#1e1e1e")
tasks_frame.pack(pady=(50, 0))

entries = []

for task in load_tasks():
    add_task(task)

add_btn = tk.Button(
    root,
    text="+",
    fg="green",
    bg="#1e1e1e",
    activebackground="#00CC00",
    font=("Arial", 12),
    width=3,
    bd=0,
    highlightthickness=0,
    command=add_button_clicked
)
add_btn.pack(pady=10)

root.mainloop()


