import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from portfolio.models import Project

projects_data = [
    {
        "title": "E-Commerce Platform",
        "description": "A full-featured e-commerce platform with Stripe integration, product variations, and an admin dashboard.",
        "tech_stack": "React, Django, PostgreSQL, Stripe",
        "github_url": "https://github.com/example/ecommerce"
    },
    {
        "title": "Task Management API",
        "description": "A robust RESTful API for managing tasks and team collaboration with JWT authentication.",
        "tech_stack": "Django REST Framework, Redis, Celery",
        "github_url": "https://github.com/example/task-api"
    },
    {
        "title": "Real-time Chat App",
        "description": "A real-time chat application supporting private messaging and group channels.",
        "tech_stack": "React, Node.js, Socket.io, MongoDB",
        "live_url": "https://chat.example.com",
        "github_url": "https://github.com/example/chat"
    },
    {
        "title": "Analytics Dashboard",
        "description": "A comprehensive dashboard for visualizing marketing data using beautiful interactive charts.",
        "tech_stack": "Vue.js, D3.js, FastAPI",
        "live_url": "https://analytics.example.com"
    },
    {
        "title": "Portfolio v1",
        "description": "The previous iteration of my personal portfolio website with a terminal-based aesthetic.",
        "tech_stack": "HTML, CSS, Vanilla JS",
        "live_url": "https://old-portfolio.example.com"
    },
    {
        "title": "Weather Progressive Web App",
        "description": "A fast, offline-capable weather application providing hyper-local forecasts.",
        "tech_stack": "Next.js, Tailwind CSS, OpenWeather API",
        "github_url": "https://github.com/example/weather-pwa"
    }
]

for data in projects_data:
    Project.objects.get_or_create(title=data["title"], defaults=data)

print("Projects created!")
