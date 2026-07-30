import tkinter as tk
from tkinter import messagebox

# ---------------------- FUNCTIONS ----------------------

def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
            for task in tasks:
                task_listbox.insert(tk.END, task.strip())
    except FileNotFoundError:
        pass


def save_tasks():
    with open("tasks.txt", "w") as file:
        tasks = task_listbox.get(0, tk.END)
        for task in tasks:
            file.write(task + "\n")


def add_task():
    task = task_entry.get()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task!")
        return

    task_listbox.insert(tk.END, task)
    task_entry.delete(0, tk.END)
    save_tasks()


def delete_task():
    try:
        selected = task_listbox.curselection()[0]
        task_listbox.delete(selected)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Please select a task!")


def update_task():
    try:
        selected = task_listbox.curselection()[0]
        new_task = task_entry.get()

        if new_task == "":
            messagebox.showwarning("Warning", "Enter updated task!")
            return

        task_listbox.delete(selected)
        task_listbox.insert(selected, new_task)
        task_entry.delete(0, tk.END)
        save_tasks()

    except:
        messagebox.showwarning("Warning", "Select a task to update!")


def complete_task():
    try:
        selected = task_listbox.curselection()[0]
        task = task_listbox.get(selected)

        if not task.startswith("✔ "):
            task_listbox.delete(selected)
            task_listbox.insert(selected, "✔ " + task)

        save_tasks()

    except:
        messagebox.showwarning("Warning", "Select a task!")


def exit_program():
    save_tasks()
    window.destroy()


# ---------------------- GUI ----------------------

window = tk.Tk()
window.title("To-Do List App")
window.geometry("450x500")
window.config(bg="#F5F5F5")


title = tk.Label(
    window,
    text="TO-DO LIST",
    font=("Arial", 18, "bold"),
    bg="#F5F5F5"
)
title.pack(pady=10)


task_entry = tk.Entry(window, width=35, font=("Arial", 12))
task_entry.pack(pady=10)


add_button = tk.Button(
    window,
    text="Add Task",
    width=15,
    command=add_task,
    bg="green",
    fg="white"
)
add_button.pack(pady=5)


task_listbox = tk.Listbox(
    window,
    width=45,
    height=15,
    font=("Arial", 12),
    selectbackground="skyblue"
)
task_listbox.pack(pady=10)


button_frame = tk.Frame(window, bg="#F5F5F5")
button_frame.pack(pady=10)


update_button = tk.Button(
    button_frame,
    text="Update",
    width=10,
    command=update_task,
    bg="orange"
)
update_button.grid(row=0, column=0, padx=5)


delete_button = tk.Button(
    button_frame,
    text="Delete",
    width=10,
    command=delete_task,
    bg="red",
    fg="white"
)
delete_button.grid(row=0, column=1, padx=5)


complete_button = tk.Button(
    button_frame,
    text="Complete",
    width=10,
    command=complete_task,
    bg="blue",
    fg="white"
)
complete_button.grid(row=0, column=2, padx=5)


exit_button = tk.Button(
    window,
    text="Exit",
    width=15,
    command=exit_program,
    bg="black",
    fg="white"
)
exit_button.pack(pady=10)


load_tasks()

window.mainloop()