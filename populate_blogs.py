import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from blog.models import Post, Tag

blogs_data = [
    {
        "title": "Mastering CSS Grid and Flexbox",
        "content": "<p>When building modern web applications, layout is everything. <strong>CSS Grid</strong> and <strong>Flexbox</strong> provide us with the tools necessary to create complex, responsive layouts with minimal code.</p><h2>Flexbox vs Grid</h2><p>While Flexbox is designed for 1-dimensional layouts (rows OR columns), Grid is designed for 2-dimensional layouts (rows AND columns). Knowing when to use which is the secret to clean CSS.</p>",
        "status": "published",
        "tags": ["CSS", "Frontend", "Design"]
    },
    {
        "title": "The Power of Django Middleware",
        "content": "<p>Middleware in Django is a framework of hooks into Django's request/response processing. It's a light, low-level 'plugin' system for globally altering Django's input or output.</p><p>We can use middleware for session management, user authentication, or even rate-limiting API endpoints.</p>",
        "status": "published",
        "tags": ["Django", "Python", "Backend"]
    },
    {
        "title": "Why TypeScript is Worth the Investment",
        "content": "<p>Switching a large codebase from JavaScript to <strong>TypeScript</strong> might seem daunting, but the long-term benefits are undeniable. The type safety alone prevents entire classes of bugs from ever reaching production.</p><ul><li>Self-documenting code</li><li>Better IDE autocomplete</li><li>Safer refactoring</li></ul>",
        "status": "published",
        "tags": ["TypeScript", "JavaScript"]
    },
    {
        "title": "Deploying apps with Docker and Nginx",
        "content": "<p>Containerizing your application ensures that it runs consistently across different environments. In this post, we discuss how to wrap a Django/Gunicorn application inside a Docker container and reverse proxy it using <strong>Nginx</strong>.</p>",
        "status": "published",
        "tags": ["Docker", "DevOps", "Nginx"]
    },
    {
        "title": "A Guide to React Server Components",
        "content": "<p>React Server Components are the newest paradigm in the React ecosystem. They allow us to render components on the server, drastically reducing the bundle size sent to the client.</p><p>This shifts the heavy lifting to the backend, resulting in blazing fast load times.</p>",
        "status": "published",
        "tags": ["React", "Next.js", "Frontend"]
    }
]

for data in blogs_data:
    post, created = Post.objects.get_or_create(
        title=data["title"],
        defaults={
            "content": data["content"],
            "status": data["status"]
        }
    )
    if created:
        for tag_name in data["tags"]:
            tag, _ = Tag.objects.get_or_create(name=tag_name)
            post.tags.add(tag)

print("Blog posts created successfully!")
