import tkinter as tk
from tkinter import ttk, messagebox
import psycopg2
import os

DB = {"host": os.getenv("DB_HOST", "localhost"),
      "database": os.getenv("DB_NAME", "db_family"),
      "user": os.getenv("DB_USER", "postgres"),
      "password": os.getenv("DB_PASSWORD", "postgres")}

def sql(query, params=(), fetch=False):
    try:
        conn = psycopg2.connect(**DB)
        cur = conn.cursor()
        cur.execute(query, params)
        res = cur.fetchall() if fetch else None
        conn.commit()
        cur.close()
        conn.close()
        return res
    except Exception as e:
        messagebox.showerror("Ошибка БД", str(e))

def load():
    tree.delete(*tree.get_children())
    query = """SELECT a.id, a.nickname, a.species, a.sex, a.age, a.main_color, a.body_type, a.sleep_place, h.city 
               FROM animals a JOIN home h ON a.home_id = h.id ORDER BY a.id"""
    for row in sql(query, fetch=True) or []:
        tree.insert("", "end", values=row)

def clear():
    e_name.delete(0, tk.END); e_spec.delete(0, tk.END); e_age.delete(0, tk.END)
    combo_sex.set(''); combo_color.set(''); combo_body.set(''); combo_sleep.set(''); combo_home.set('')

def on_select(e):
    if tree.selection():
        clear()
        vals = tree.item(tree.selection()[0])['values']
        e_name.insert(0, vals[1])
        e_spec.insert(0, vals[2])
        combo_sex.set(vals[3])
        e_age.insert(0, vals[4])
        combo_color.set(vals[5])
        combo_body.set(vals[6])
        combo_sleep.set(vals[7])
        combo_home.set(vals[8])

def add(): 
    sql("""INSERT INTO animals (nickname, species, sex, main_color, age, body_type, sleep_place, home_id) 
           SELECT %s, %s, %s, %s, %s, %s, %s, id FROM home WHERE city = %s""", 
        (e_name.get(), e_spec.get(), combo_sex.get(), combo_color.get(), e_age.get(), combo_body.get(), combo_sleep.get(), combo_home.get()))
    load(); clear()

def upd():
    if not tree.selection(): return messagebox.showwarning("Внимание", "Выбери питомца!")
    sql("""UPDATE animals 
           SET nickname=%s, species=%s, sex=%s, main_color=%s, age=%s, body_type=%s, sleep_place=%s, 
               home_id = (SELECT id FROM home WHERE city = %s)
           WHERE id=%s""", 
        (e_name.get(), e_spec.get(), combo_sex.get(), combo_color.get(), e_age.get(), combo_body.get(), combo_sleep.get(), combo_home.get(), tree.item(tree.selection()[0])['values'][0]))
    load(); clear()

def delete():
    if not tree.selection(): return messagebox.showwarning("Внимание", "Выбери питомца!")
    sql("DELETE FROM animals WHERE id=%s", (tree.item(tree.selection()[0])['values'][0],))
    load(); clear()

root = tk.Tk(); root.title("Питомцы"); root.geometry("1900x1000")

f = tk.Frame(root, pady=10); f.pack()

tk.Label(f, text="Кличка:").grid(row=0, column=0)
e_name = tk.Entry(f); e_name.grid(row=0, column=1, padx=5)

tk.Label(f, text="Вид:").grid(row=0, column=2)
e_spec = tk.Entry(f); e_spec.grid(row=0, column=3, padx=5)

tk.Label(f, text="Пол:").grid(row=0, column=4)
combo_sex = ttk.Combobox(f, values=('М', 'Ж', 'не указан'), width=10); combo_sex.grid(row=0, column=5, padx=5)

tk.Label(f, text="Возраст:").grid(row=0, column=6)
e_age = tk.Entry(f, width=5); e_age.grid(row=0, column=7, padx=5)

tk.Label(f, text="Цвет:").grid(row=1, column=0, pady=10)
combo_color = ttk.Combobox(f, values=('чёрный', 'белый', 'серый', 'рыжий', 'коричневый', 'пятнистый', 'разноцветный', 'другое'), width=15); combo_color.grid(row=1, column=1, padx=5)

tk.Label(f, text="Телосложение:").grid(row=1, column=2)
combo_body = ttk.Combobox(f, values=('тощий', 'нормальный', 'упитанный', 'толстый'), width=12); combo_body.grid(row=1, column=3, padx=5)

tk.Label(f, text="Место сна:").grid(row=1, column=4)
combo_sleep = ttk.Combobox(f, values=('будка', 'лежанка', 'диван', 'кровать', 'домик', 'другое'), width=10); combo_sleep.grid(row=1, column=5, padx=5)

tk.Label(f, text="Город:").grid(row=1, column=6)
combo_home = ttk.Combobox(f, values=('Северный', 'Заречье', 'Солнечный'), width=15); combo_home.grid(row=1, column=7, padx=5)

b = tk.Frame(root, pady=15); b.pack()
tk.Button(b, text="Добавить", command=add, bg="lightgreen", width=15).pack(side=tk.LEFT, padx=5)
tk.Button(b, text="Обновить", command=upd, bg="lightyellow", width=15).pack(side=tk.LEFT, padx=5)
tk.Button(b, text="Удалить", command=delete, bg="lightcoral", width=15).pack(side=tk.LEFT, padx=5)

cols = ("id", "nickname", "species", "sex", "age", "main_color", "body_type", "sleep_place", "city")
tree = ttk.Treeview(root, columns=cols, show="headings")
for c in cols: tree.heading(c, text=c.capitalize())
tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
tree.bind("<<TreeviewSelect>>", on_select)

load()
root.mainloop()