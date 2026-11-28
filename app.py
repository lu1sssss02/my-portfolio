from flask import Flask, render_template, request, redirect
# Импортируем функции для заявок и отзывов
from models import init_db, save_lead, get_all_reviews, init_reviews_db

app = Flask(__name__)

# Инициализируем базы данных при запуске
init_db()
init_reviews_db()


@app.route("/")
def index():
    # Получаем отзывы из базы данных
    reviews = get_all_reviews()
    # Передаем их в HTML (теперь в index.html доступна переменная reviews)
    return render_template("index.html", reviews=reviews)


@app.route("/case/<int:case_id>")
def case_page(case_id):
    cases = {
        1: {
            "title": "Интернет-магазин одежды",
            "task": "Создать современный интернет-магазин с удобной корзиной и оплатой.",
            "solution": "Разработал дизайн, сверстал адаптивный шаблон, настроил корзину.",
            "result": "Клиент получил полностью рабочий магазин, который приносит продажи.",
            "image": "case1.jpg"  # <--- ДОБАВЛЯЕМ ИМЯ КАРТИНКИ
        },
        2: {
            "title": "Сайт для студии дизайна",
            "task": "Сделать портфолио с вау-эффектом.",
            "solution": "Использовал 3D-анимации и плавный скролл.",
            "result": "Студия отметила рост заявок на 40%.",
            "image": "case2.jpg"  # <--- ДОБАВЛЯЕМ ИМЯ КАРТИНКИ
        },
        3: {
            "title": "Лендинг для IT-курсов",
            "task": "Создать продающую страницу для запуска обучения.",
            "solution": "Проработал структуру, добавил блоки с отзывами.",
            "result": "Конверсия в заявку составила 8%.",
            "image": "case3.jpg"  # <--- ДОБАВЛЯЕМ ИМЯ КАРТИНКИ
        }
    }

    if case_id not in cases:
        return render_template('404.html'), 404

    # Передаем в шаблон и данные, и имя картинки
    return render_template("case.html", case_data=cases[case_id], case_image=cases[case_id]["image"])


@app.route("/submit_form", methods=["POST"])
def submit_form():
    name = request.form.get("name")
    contact = request.form.get("contact")
    method = request.form.get("method")

    if name and contact:
        save_lead(name, contact, method)

    return redirect("/thanks")


@app.route("/thanks")
def thanks():
    return render_template("thanks.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


# Секретная страница для просмотра заявок
@app.route("/admin_leads_123")
def admin_leads():
    from models import get_all_leads
    leads = get_all_leads()
    html = "<div style='background:#000; color:#fff; min-height:100vh; padding:50px; font-family:sans-serif;'>"
    html += "<h1>Все заявки</h1><ul>"
    for lead in leads:
        html += f"<li style='margin-bottom:15px; border-bottom:1px solid #333; padding-bottom:10px;'><b>{lead[4]}</b><br>Имя: {lead[1]}<br>Контакт: {lead[2]}<br>Способ: {lead[3]}</li>"
    html += "</ul><a href='/' style='color:#fff;'>На главную</a></div>"
    return html


@app.route("/sitemap.xml")
def sitemap():
    # Базовый URL (в будущем заменишь на свой домен, например https://my-site.ru)
    base_url = "http://127.0.0.1:5000"

    # Список страниц для индексации
    pages = [
        "/",
        "/case/1",
        "/case/2",
        "/case/3",
        "/privacy"
    ]

    # Формируем XML
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for page in pages:
        xml += f' <url>\n <loc>{base_url}{page}</loc>\n <changefreq>weekly</changefreq>\n </url>\n'
    xml += '</urlset>'

    return xml, 200, {'Content-Type': 'application/xml'}

if __name__ == "__main__":
    app.run(debug=False)