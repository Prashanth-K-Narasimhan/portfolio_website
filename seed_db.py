import os
import django
from django.core.files import File

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from portfolio.models import Project
from blog.models import Post, Tag

print("Clearing existing data...")
Project.objects.all().delete()
Post.objects.all().delete()
Tag.objects.all().delete()

print("Creating tags...")
tag1 = Tag.objects.create(name="Django")
tag2 = Tag.objects.create(name="React")
tag3 = Tag.objects.create(name="Tailwind")
tag4 = Tag.objects.create(name="Python")

print("Creating projects with AI generated images...")
p1 = Project.objects.create(
    title="DataPulse Analytics",
    description="A high-performance analytics dashboard built for enterprise clients. Features real-time data streaming, interactive charting, and advanced filtering capabilities.",
    tech_stack="Django, React, Tailwind CSS",
    github_url="https://github.com",
    live_url="https://example.com"
)
with open(r"C:\Users\Admin\.gemini\antigravity\brain\eea4ab63-4166-49d1-8a4f-5226c9bdb4b5\project_dashboard_1777827654645.png", 'rb') as f:
    p1.image.save("dashboard.png", File(f))

p2 = Project.objects.create(
    title="FinTrack Mobile",
    description="A sleek and intuitive finance tracking mobile application. Allows users to categorize expenses, set budgets, and view beautiful monthly breakdown reports.",
    tech_stack="React Native, Node.js",
    github_url="https://github.com",
    live_url="https://example.com"
)
with open(r"C:\Users\Admin\.gemini\antigravity\brain\eea4ab63-4166-49d1-8a4f-5226c9bdb4b5\project_mobile_1777827668328.png", 'rb') as f:
    p2.image.save("mobile.png", File(f))

p3 = Project.objects.create(
    title="Aura E-Commerce",
    description="A minimalist e-commerce storefront for a high-end fashion brand. Features a blazing-fast shopping cart, seamless checkout via Stripe, and dynamic inventory management.",
    tech_stack="Next.js, Stripe, Django",
    github_url="https://github.com",
    live_url="https://example.com"
)
with open(r"C:\Users\Admin\.gemini\antigravity\brain\eea4ab63-4166-49d1-8a4f-5226c9bdb4b5\project_ecommerce_1777827683418.png", 'rb') as f:
    p3.image.save("ecommerce.png", File(f))

print("Creating blog posts...")
post1 = Post.objects.create(
    title="Building Scalable Systems with Django",
    content="<p>When building applications that need to scale, choosing the right architecture is critical. In this post, we explore how Django's ORM and caching strategies can be utilized to handle millions of requests.</p><h2>The N+1 Problem</h2><p>One of the most common performance bottlenecks is the N+1 query problem, which we recently solved using <code>prefetch_related</code>!</p>",
    status="published"
)
post1.tags.add(tag1, tag4)

post2 = Post.objects.create(
    title="Why I switched to Tailwind CSS",
    content="<p>For years I used standard CSS or preprocessors like SASS. But after trying Tailwind CSS on a recent project, my workflow has completely changed. Here is why utility-first CSS is the future.</p><ul><li>Rapid prototyping</li><li>No more naming classes</li><li>Highly customizable</li></ul>",
    status="published"
)
post2.tags.add(tag3)

post3 = Post.objects.create(
    title="Understanding React Hooks",
    content="<p>React hooks fundamentally changed how we write components. In this guide, I break down <code>useState</code>, <code>useEffect</code>, and custom hooks with practical, real-world examples.</p>",
    status="published"
)
post3.tags.add(tag2)

print("Database seeded successfully!")
