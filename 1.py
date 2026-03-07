import sqlite3
import tkinter as tk
from tkinter import ttk

# Подключение к БД
conn = sqlite3.connect('my_database.db')
cursor = conn.cursor()

# Создание таблицы
cursor.execute('''
CREATE TABLE IF NOT EXISTS Users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT NOT NULL,
    age INTEGER
)
''')
conn.commit()

#добавить запись
def add():
    cursor.execute("INSERT INTO Users (username, email, age) VALUES (?, ?, ?)",
                   (name_entry.get(), email_entry.get(), age_entry.get()))
    conn.commit()
    show_db()
    
#обновить запись
def update():
    selected = tree.selection()
    if selected:
        user_id = tree.item(selected[0])['values'][0]
        cursor.execute("UPDATE Users SET username=?, email=?, age=? WHERE id=?", 
                      (name_entry.get(), email_entry.get(), age_entry.get(), user_id))
        conn.commit()
        show_db()
        
#удалить запись
def delete():
    selected = tree.selection()
    if selected:
        user_id = tree.item(selected[0])['values'][0]
        cursor.execute("DELETE FROM Users WHERE id=?", (user_id,))
        conn.commit()
        show_db()
        
#вывести записи
def show_db():
    for row in tree.get_children():
        tree.delete(row)
    
    cursor.execute("SELECT * FROM Users")
    for user in cursor.fetchall():
        tree.insert('', tk.END, values=user)

#выбрать запись из таблицы
def izmenenia(event):
    selected = tree.selection()
    if selected:
        user = tree.item(selected[0])['values']
        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        age_entry.delete(0, tk.END)
        name_entry.insert(0, user[1])
        email_entry.insert(0, user[2])
        age_entry.insert(0, user[3])

#очистить поля
def clear_fields():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)

# Создание окна
root = tk.Tk()
root.title("База данных Users")
root.geometry("800x500")

# Верхняя рамка для полей ввода
top_frame = tk.Frame(root)
top_frame.pack(pady=10)

# Поля ввода в одной строке
tk.Label(top_frame, text="Имя:").grid(row=0, column=0, padx=5)
name_entry = tk.Entry(top_frame, width=20)
name_entry.grid(row=0, column=1, padx=5)

tk.Label(top_frame, text="Email:").grid(row=0, column=2, padx=5)
email_entry = tk.Entry(top_frame, width=25)
email_entry.grid(row=0, column=3, padx=5)

tk.Label(top_frame, text="Возраст:").grid(row=0, column=4, padx=5)
age_entry = tk.Entry(top_frame, width=10)
age_entry.grid(row=0, column=5, padx=5)

# Средняя рамка для кнопок
mid_frame = tk.Frame(root)
mid_frame.pack(pady=10)

tk.Button(mid_frame, text="Добавить", command=add, width=12).pack(side=tk.LEFT, padx=5)
tk.Button(mid_frame, text="Обновить", command=update, width=12).pack(side=tk.LEFT, padx=5)
tk.Button(mid_frame, text="Удалить", command=delete, width=12).pack(side=tk.LEFT, padx=5)
tk.Button(mid_frame, text="Очистить", command=clear_fields, width=12).pack(side=tk.LEFT, padx=5)

# Таблица (без рамки)
columns = ('id', 'username', 'email', 'age')
tree = ttk.Treeview(root, columns=columns, show='headings', height=15)
tree.heading('id', text='ID')
tree.heading('username', text='Имя')
tree.heading('email', text='Email')
tree.heading('age', text='Возраст')

tree.column('id', width=50)
tree.column('username', width=150)
tree.column('email', width=250)
tree.column('age', width=80)

tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# Привязываем событие
tree.bind('<<TreeviewSelect>>', izmenenia)

# Показываем данные
show_db()

root.mainloop()
conn.close()
