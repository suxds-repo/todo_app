# 📝 ToDo App — FastAPI + PostgreSQL

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-latest-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-blue)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-red)
![Docker](https://img.shields.io/badge/Docker-Compose-blue)

---

## 📌 О проекте

**ToDo App** — небольшое backend-приложение для управления задачами с регистрацией пользователей и HTML-интерфейсом.

- REST API на **FastAPI**
- Хранение данных в **PostgreSQL**
- ORM: **SQLAlchemy**
- Docker + Docker Compose
- Простой HTML + Fetch API вместо Swagger UI

---

## ⚡ Основные возможности

### 👤 Пользователи
- ✅ Регистрация пользователя  
- ✅ Проверка уникальности email и username  
- ✅ Безопасное хранение паролей (bcrypt)  

### ✅ Задачи
- ✅ Создание задач  
- ✅ Получение списка задач  
- ✅ Обновление задач  
- ✅ Удаление задач  
- ✅ Отметка выполнения (`done`)  

### 🔐 Доступ
- ✅ HTML-интерфейс вместо `/docs`

---

## 🛠 Технологии

| Backend        | База данных | ORM          | Frontend | Инфраструктура |
|---------------|------------|--------------|----------|----------------|
| Python 3.12   | PostgreSQL | SQLAlchemy   | HTML + JS | Docker         |
| FastAPI       |            |              | Fetch API | Docker Compose |

---

## 🗂 Структура проекта

```text
todo_app/
├── app/
│   ├── api/
│   │   └── routes.py
│   ├── crud.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── static/
│       ├── register.html
│       └── tasks.html
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## 🚀 Запуск локально

### 1️⃣ Клонировать репозиторий
```bash
git clone https://github.com/suxds-repo/todo-app.git
cd todo-app
```
### 2️⃣ Запуск через Docker
```bash
docker-compose up --build
```
### 3️⃣ Открыть в браузере

🔐 Регистрация: http://localhost:8000

📝 Задачи: http://localhost:8000/static/tasks.html

---

# 🔑 Переменные окружения

Для PostgreSQL в .env:
```bash
DATABASE_URL=postgresql://user:password@localhost:port/your_db
```
