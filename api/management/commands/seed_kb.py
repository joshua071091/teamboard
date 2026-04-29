from django.core.management.base import BaseCommand
from api.models import KBEntry

class Command(BaseCommand):
    help = "Seed KB data"

    def handle(self, *args, **kwargs):
        data = [
            ("What is JWT?", "JWT is used for authentication", "general"),
            ("What is select_related?", "SQL join optimization", "database"),
            ("What is transaction.atomic?", "Ensures atomic DB ops", "database"),
            ("What is REST API?", "API architecture", "api"),
            ("What is AWS?", "Cloud platform", "cloud"),
            ("What is Django?", "Python framework", "framework"),
            ("What is Docker?", "Container tool", "cloud"),
            ("What is Q object?", "Complex queries", "database"),
            ("What is indexing?", "Performance boost", "database"),
            ("What is ORM?", "Object Relational Mapping", "database"),
        ]

        for q, a, c in data:
            KBEntry.objects.create(question=q, answer=a, category=c)

        self.stdout.write(self.style.SUCCESS("KB data seeded!"))