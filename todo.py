import tkinter as tk
from tkinter import messagebox
import json
import os

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Todo")
        self.root.geometry("450x550")
        
        self.tasks = self.load_tasks()

        tk.Label(root, text="Назва завдання:", font=("Arial", 10, "bold")).pack(pady=(10, 0))
        self.title_entry = tk.Entry(root, font=("Arial", 11), width=40)
        self.title_entry.pack(pady=5)
        self.title_entry.focus_set()

        tk.Label(root, text="Опис / Коментар:", font=("Arial", 10, "bold")).pack(pady=(5, 0))
        self.desc_entry = tk.Entry(root, font=("Arial", 11), width=40)
        self.desc_entry.pack(pady=5)

        self.add_button = tk.Button(root, text="Додати завдання (Enter)", 
                                   command=self.add_task, bg="#4CAF50", fg="white", width=30)
        self.add_button.pack(pady=15)

        tk.Label(root, text="Ваші плани:", font=("Arial", 10, "italic")).pack()
        self.tasks_listbox = tk.Listbox(root, font=("Arial", 11), width=50, height=12)
        self.tasks_listbox.pack(pady=10, padx=15)

        self.delete_button = tk.Button(root, text="Видалити обране (Del)", 
                                      command=self.delete_task, bg="#f44336", fg="white", width=30)
        self.delete_button.pack(pady=5)

        self.root.bind('<Return>', lambda event: self.add_task())
        self.root.bind('<Delete>', lambda event: self.delete_task())

        self.update_listbox()

    def load_tasks(self):
        if os.path.exists("tasks.json"):
            try:
                with open("tasks.json", "r", encoding="utf-8") as f:
                    data = json.load(f)
                    if data and isinstance(data[0], str):
                        return [{"title": t, "description": ""} for t in data]
                    return data
            except:
                return []
        return []

    def save_tasks(self):
        with open("tasks.json", "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, indent=4, ensure_ascii=False)

    def add_task(self):
        title = self.title_entry.get().strip()
        description = self.desc_entry.get().strip()
        
        if title:
            self.tasks.append({
                "title": title,
                "description": description
            })
            self.update_listbox()
            self.save_tasks()
            
            self.title_entry.delete(0, tk.END)
            self.desc_entry.delete(0, tk.END)
            self.title_entry.focus_set()
        else:
            messagebox.showwarning("Увага", "Назва завдання обов'язкова!")

    def delete_task(self):
        selection = self.tasks_listbox.curselection()
        if selection:
            index = selection[0]
            self.tasks.pop(index)
            self.update_listbox()
            self.save_tasks()

    def update_listbox(self):
        self.tasks_listbox.delete(0, tk.END)
        for task in self.tasks:
            if isinstance(task, dict):
                display_text = f" {task.get('title', 'Без назви')}"
                if task.get('description'):
                    display_text += f" — {task['description']}"
            else:
                display_text = f" {task}"
            
            self.tasks_listbox.insert(tk.END, display_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()