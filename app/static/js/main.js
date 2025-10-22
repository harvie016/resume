// Анимация навыков
function animateSkills() {
    const skillItems = document.querySelectorAll('.skill-item');
    skillItems.forEach((item, index) => {
        setTimeout(() => {
            item.classList.add('visible');
        }, index * 100);
    });
}

// Загрузка статистики
async function loadStats() {
    const response = await fetch('/api/stats');
    const stats = await response.json();
    
    Object.entries(stats).forEach(([key, value]) => {
        const element = document.getElementById(`stat-${key}`);
        if (element) {
            animateNumber(element, 0, value);
        }
    });
}

// Анимация чисел
function animateNumber(element, start, end) {
    const duration = 2000;
    const steps = 60;
    const step = (end - start) / steps;
    let current = start;
    
    const timer = setInterval(() => {
        current += step;
        element.textContent = Math.round(current);
        
        if (current >= end) {
            element.textContent = end;
            clearInterval(timer);
        }
    }, duration / steps);
}

// Интерактивная временная шкала
async function loadTimeline() {
    // Защита: если в контейнере уже есть элементы, не загружаем снова
    const timeline = document.getElementById('timeline');
    if (!timeline) return;
    if (timeline.querySelector('.timeline-item')) {
        // уже есть элементы — пропускаем загрузку (чтобы избежать дублирования)
        return;
    }

    const response = await fetch('/api/timeline');
    const timelineData = await response.json();
    
    timelineData.forEach(item => {
        const timelineItem = createTimelineItem(item);
        timeline.appendChild(timelineItem);
    });
}

function createTimelineItem(item) {
    const div = document.createElement('div');
    div.className = `timeline-item ${item.type}`;
    div.innerHTML = `
        <div class="timeline-date">${item.date}</div>
        <div class="timeline-content">
            <h4>${item.title}</h4>
            <h5>${item.subtitle}</h5>
            ${item.content ? `<p>${item.content}</p>` : ''}
        </div>
    `;
    return div;
}

// Форма обратной связи
async function handleContactForm(event) {
    event.preventDefault();
    const form = event.target;
    const formData = new FormData(form);
    
    try {
        const response = await fetch('/api/contact', {
            method: 'POST',
            body: formData
        });
        const result = await response.json();
        
        if (result.status === 'success') {
            showNotification('Сообщение успешно отправлено!', 'success');
            form.reset();
        } else {
            showNotification('Ошибка при отправке сообщения', 'error');
        }
    } catch (error) {
        showNotification('Произошла ошибка', 'error');
    }
}

function showNotification(message, type) {
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// Инициализация
document.addEventListener('DOMContentLoaded', () => {
    animateSkills();
    loadStats();
    loadTimeline();
    
    const contactForm = document.getElementById('contact-form');
    if (contactForm) {
        contactForm.addEventListener('submit', handleContactForm);
    }
    
    // Проекты теперь отображаются статично — интерактивная кнопка деталей удалена

    // Кнопка копирования email
    const copyBtn = document.getElementById('btn-copy-email');
    const footerCopy = document.getElementById('footer-copy-email');
    function copyEmail() {
        const emailEl = document.getElementById('contact-email');
        if (!emailEl) return;
        const email = emailEl.textContent.trim();
        navigator.clipboard.writeText(email).then(() => {
            showNotification('Email скопирован в буфер', 'success');
        }).catch(() => {
            showNotification('Не удалось скопировать', 'error');
        });
    }
    if (copyBtn) copyBtn.addEventListener('click', copyEmail);
    if (footerCopy) footerCopy.addEventListener('click', copyEmail);

    // Печать/скачивание CV
    const printBtn = document.getElementById('btn-print');
    if (printBtn) printBtn.addEventListener('click', () => {
        // Скрыть интерактивные элементы перед печатью
        document.body.classList.add('printing');
        window.print();
        setTimeout(() => document.body.classList.remove('printing'), 500);
    });

    // Переключатель темы (дополнительно сохраняем в localStorage)
    const themeBtn = document.getElementById('btn-theme');
    function applyTheme(name) {
        if (name === 'light') {
            document.documentElement.style.setProperty('--bg', '#ffffff');
            document.documentElement.style.setProperty('--panel', '#f8f8f8');
            document.documentElement.style.setProperty('--text-light', '#111');
        } else {
            document.documentElement.style.setProperty('--bg', '#0b0b0b');
            document.documentElement.style.setProperty('--panel', '#171717');
            document.documentElement.style.setProperty('--text-light', '#fff');
        }
    }
    const saved = localStorage.getItem('theme');
    if (saved) applyTheme(saved);
    if (themeBtn) themeBtn.addEventListener('click', () => {
        const current = localStorage.getItem('theme') === 'light' ? 'dark' : 'light';
        localStorage.setItem('theme', current);
        applyTheme(current);
        showNotification(`Тема переключена: ${current}`, 'success');
    });
});