from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tech_stack = models.CharField(max_length=200, help_text="E.g., Django, Tailwind, PostgreSQL")
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    live_url = models.URLField(blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    is_featured = models.BooleanField(default=False, help_text="Check this to display the project on the homepage")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
