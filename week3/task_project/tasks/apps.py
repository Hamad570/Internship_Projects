from django.apps import AppConfig
from django.db.models.signals import post_migrate

def seed_tasks(sender, **kwargs):
    from .models import Task
    if Task.objects.count() == 0:
        Task.objects.bulk_create([
            Task(title="Complete Week 3 backend assignment", done=False),
            Task(title="Review SQLite database structure", done=True),
            Task(title="Test all CRUD endpoints with curl", done=False),
        ])

class TasksConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'tasks'

    def ready(self):
        post_migrate.connect(seed_tasks, sender=self)