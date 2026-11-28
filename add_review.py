from models import init_reviews_db, save_review


def main():
    print("--- Добавление нового отзыва ---")
    name = input("Имя клиента: ")
    role = input("Кто он (должность/компания): ")
    text = input("Текст отзыва: ")

    # Сохраняем в базу
    save_review(name, role, text)
    print("✅ Отзыв успешно добавлен! Обнови страницу в браузере, чтобы увидеть его.")


if __name__ == "__main__":
    init_reviews_db()
    main()