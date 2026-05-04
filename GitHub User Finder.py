import tkinter as tk
from tkinter import messagebox, Listbox, Scrollbar
import requests
import json
import os

# Функция для сохранения избранных пользователей в файл JSON
def save_favorites():
    with open("favorites.json", "w") as file:
        json.dump(favorites, file, indent=4)

# Функция для загрузки избранных пользователей из файла JSON
def load_favorites():
    if os.path.exists("favorites.json"):
        with open("favorites.json", "r") as file:
            return json.load(file)
    return []

# Функция для поиска пользователя GitHub
def search_user():
    username = entry_search.get()
    if not username:
        messagebox.showerror("Ошибка ввода", "Поле поиска не должно быть пустым.")
        return

    response = requests.get(f"https://api.github.com/users/{username}")
    if response.status_code == 404:
        messagebox.showerror("Пользователь не найден", "Пользователь не существует.")
        return

    user_data = response.json()
    user_info = f"{user_data['login']} - {user_data['html_url']}"
    listbox_results.insert(tk.END, user_info)

# Функция для добавления пользователя в избранное
def add_to_favorites():
    try:
        selected_index = listbox_results.curselection()[0]
        selected_user = listbox_results.get(selected_index)
        user_login = selected_user.split(" - ")[0]
        if user_login not in favorites:
            favorites.append(user_login)
            save_favorites()
            messagebox.showinfo("Добавлено", f"{user_login} добавлен в избранное.")
        else:
            messagebox.showwarning("Уже в избранном", f"{user_login} уже есть в избранных.")
    except IndexError:
        messagebox.showerror("Ошибка", "Выберите пользователя для добавления в избранное.")

# Загрузка избранных пользователей при запуске
favorites = load_favorites()

# Создаем основное окно
window = tk.Tk()
window.title("GitHub User Finder")
window.geometry("400x400")

# Поле ввода для поиска
tk.Label(window, text="Введите имя пользователя GitHub:").pack(pady=5)
entry_search = tk.Entry(window)
entry_search.pack(pady=5)

# Кнопка поиска
button_search = tk.Button(window, text="Поиск", command=search_user)
button_search.pack(pady=10)

# Список для отображения результатов поиска
listbox_results = Listbox(window)
listbox_results.pack(pady=5, fill=tk.BOTH, expand=True)

# Кнопка добавления в избранные
button_favorite = tk.Button(window, text="Добавить в избранные", command=add_to_favorites)
button_favorite.pack(pady=10)

# Запуск основного цикла приложения
window.mainloop()
