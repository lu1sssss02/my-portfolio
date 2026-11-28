import sqlite3
from models import delete_review


def main():
    # Подключаемся к базе, чтобы показать список отзывов
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id, name, text FROM reviews ORDER BY id')
    reviews = cursor.fetchall()
    conn.close()

    if not reviews:
        print("База отзывов пуста.")
        return

    print("--- Список отзывов ---")
    for r in reviews:
        print(f"ID: {r[0]} | Имя: {r[1]} | Текст: {r[2][:30]}...")

    print("\n--- Удаление отзыва ---")
    try:
        review_id = int(input("Введите ID отзыва, который хотите удалить: "))

        # Проверяем, существует ли такой ID (чтобы не удалить лишнего)
        if any(r[0] == review_id for r in reviews):
            delete_review(review_id)
            print(f"✅ Отзыв с ID {review_id} успешно удален!")
        else:
            print("❌ Отзыв с таким ID не найден.")

    except ValueError:
        print("❌ Ошибка: нужно ввести число (ID).")


if __name__ == "__main__":
    main()