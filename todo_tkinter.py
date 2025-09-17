import tkinter as tk
from tkinter import messagebox
import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎨 Colorful To-Do List")
        self.root.geometry("420x550")
        self.root.configure(bg="#f0f4f7")
        self.root.resizable(False, False)

        self.tasks = load_tasks()

        self.create_widgets()
        self.refresh_task_list()

    def create_widgets(self):
        # Entry
        self.entry = tk.Entry(self.root, font=("Segoe UI", 14), bg="#ffffff", fg="#333")
        self.entry.pack(pady=15, padx=20, fill=tk.X)

        # Buttons
        button_frame = tk.Frame(self.root, bg="#f0f4f7")
        button_frame.pack(pady=5)

        self.add_btn = tk.Button(button_frame, text="➕ Add", command=self.add_task, bg="#4CAF50", fg="white", width=10)
        self.add_btn.grid(row=0, column=0, padx=5)

        self.complete_btn = tk.Button(button_frame, text="✔ Done", command=self.complete_task, bg="#2196F3", fg="white", width=10)
        self.complete_btn.grid(row=0, column=1, padx=5)

        self.delete_btn = tk.Button(button_frame, text="🗑 Delete", command=self.delete_task, bg="#f44336", fg="white", width=10)
        self.delete_btn.grid(row=0, column=2, padx=5)

        # Task List (Listbox with Scrollbar)
        list_frame = tk.Frame(self.root, bg="#f0f4f7")
        list_frame.pack(padx=20, pady=15, fill=tk.BOTH, expand=True)

        self.scrollbar = tk.Scrollbar(list_frame)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.task_listbox = tk.Listbox(
            list_frame,
            font=("Segoe UI", 12),
            height=15,
            yscrollcommand=self.scrollbar.set,
            selectbackground="#cce7ff",
            activestyle='none'
        )
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.config(command=self.task_listbox.yview)

    def refresh_task_list(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            title = task["title"]
            status = task["completed"]
            display = f"[✔] {title}" if status else f"[ ] {title}"
            self.task_listbox.insert(tk.END, display)

            # Color coding
            index = self.task_listbox.size() - 1
            if status:
                self.task_listbox.itemconfig(index, {'fg': 'green'})
            else:
                self.task_listbox.itemconfig(index, {'fg': 'red'})

    def add_task(self):
        title = self.entry.get().strip()
        if title:
            self.tasks.append({"title": title, "completed": False})
            self.entry.delete(0, tk.END)
            self.refresh_task_list()
        else:
            messagebox.showwarning("⚠️ Warning", "Task cannot be empty!")

    def complete_task(self):
        index = self.task_listbox.curselection()
        if index:
            idx = index[0]
            self.tasks[idx]["completed"] = True
            self.refresh_task_list()
        else:
            messagebox.showinfo("Info", "Select a task to mark as completed.")

    def delete_task(self):
        index = self.task_listbox.curselection()
        if index:
            idx = index[0]
            task_title = self.tasks[idx]["title"]
            confirm = messagebox.askyesno("Confirm Delete", f"Delete task '{task_title}'?")
            if confirm:
                self.tasks.pop(idx)
                self.refresh_task_list()
        else:
            messagebox.showinfo("Info", "Select a task to delete.")

    def on_close(self):
        save_tasks(self.tasks)
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()
