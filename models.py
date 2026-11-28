import sqlite3

# Функция для создания базы данных и таблицы (если их еще нет)
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            contact TEXT NOT NULL,
            method TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Функция для сохранения новой заявки
def save_lead(name, contact, method):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO leads (name, contact, method) VALUES (?, ?, ?)',
        (name, contact, method)
    )
    conn.commit()
    conn.close()

# Функция для получения всех заявок (понадобится для просмотра)
def get_all_leads():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM leads ORDER BY created_at DESC')
    leads = cursor.fetchall()
    conn.close()
    return leads

# --- РАБОТА С ОТЗЫВАМИ ---

# Создаем таблицу для отзывов
def init_reviews_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            text TEXT NOT NULL,
            rating INTEGER DEFAULT 5,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Сохраняем новый отзыв
def save_review(name, role, text, rating=5):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO reviews (name, role, text, rating) VALUES (?, ?, ?, ?)',
        (name, role, text, rating)
    )
    conn.commit()
    conn.close()

# Получаем все отзывы (для вывода на сайт)
def get_all_reviews():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT name, role, text, rating FROM reviews ORDER BY created_at DESC')
    reviews = cursor.fetchall()
    conn.close()
    return reviews

# Функция для удаления отзыва по его ID
def delete_review(review_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM reviews WHERE id = ?', (review_id,))
    conn.commit()
    conn.close()