document.addEventListener("DOMContentLoaded", () => {

    // 1. АНИМАЦИЯ ПОЯВЛЕНИЯ ПРИ ЗАГРУЗКЕ (GSAP)
    gsap.from(".anim-title", { y: 50, opacity: 0, duration: 1, ease: "power3.out" });
    gsap.from(".anim-text", { y: 30, opacity: 0, duration: 1, delay: 0.3, ease: "power3.out" });
    gsap.from(".anim-btn", { y: 20, opacity: 0, duration: 1, delay: 0.6, ease: "power3.out" });

    // 2. 3D ЭФФЕКТ ПРИ ДВИЖЕНИИ МЫШИ
    const card = document.getElementById("3d-card");
    if (card) {
        card.addEventListener("mousemove", (e) => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;
            const rotateX = ((y - centerY) / centerY) * -20;
            const rotateY = ((x - centerX) / centerX) * 20;
            card.style.transform = `rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale(1.05)`;
        });
        card.addEventListener("mouseleave", () => {
            card.style.transform = `rotateX(0) rotateY(0) scale(1)`;
            card.style.transition = "transform 0.5s ease";
        });
        card.addEventListener("mouseenter", () => {
            card.style.transition = "none";
        });
    }

    // 3. ЭФФЕКТ МАГНИТНЫХ КНОПОК
    const magneticButtons = document.querySelectorAll(".magnetic");
    magneticButtons.forEach(btn => {
        btn.addEventListener("mousemove", (e) => {
            const rect = btn.getBoundingClientRect();
            const x = e.clientX - rect.left - rect.width / 2;
            const y = e.clientY - rect.top - rect.height / 2;
            gsap.to(btn, { x: x / 3, y: y / 3, duration: 0.3, ease: "power2.out" });
        });
        btn.addEventListener("mouseleave", () => {
            gsap.to(btn, { x: 0, y: 0, duration: 0.5, ease: "elastic.out(1, 0.3)" });
        });
    });

    // 4. АККОРДЕОН ДЛЯ FAQ
    const faqQuestions = document.querySelectorAll('.faq__question');
    faqQuestions.forEach(question => {
        question.addEventListener('click', () => {
            const item = question.parentElement;
            document.querySelectorAll('.faq__item').forEach(otherItem => {
                if (otherItem !== item) {
                    otherItem.classList.remove('active');
                }
            });
            item.classList.toggle('active');
        });
    });

    // 5. ЛОГИКА МОДАЛЬНОГО ОКНА (POP-UP)
    const modal = document.getElementById('modal');
    const openModalBtns = document.querySelectorAll('.open-modal');
    const closeModalBtn = document.querySelector('.modal__close');
    const overlay = document.querySelector('.modal__overlay');

    openModalBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            modal.classList.add('active');
        });
    });

    if (closeModalBtn) {
        closeModalBtn.addEventListener('click', () => modal.classList.remove('active'));
    }
    if (overlay) {
        overlay.addEventListener('click', () => modal.classList.remove('active'));
    }

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && modal) {
            modal.classList.remove('active');
        }
    });

});
