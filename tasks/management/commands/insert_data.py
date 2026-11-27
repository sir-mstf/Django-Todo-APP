import faker
from django.core.management import BaseCommand
from accounts import models
from ...models import Todo


class Command(BaseCommand):

    def handle(self, *args, **options):
        fake = faker.Faker()
        fake_email = fake.email()
        user = models.User.objects.create_user(
            username=fake_email,
            email=fake_email,
            password='A/@1234567'
        )
        # user.avatar = "images/avatars/N-Queens-BFS.png"
        # user.save()

        for i in range(10):
            Todo.objects.create(
                owner=user,
                title=fake.sentence(),
                description=fake.paragraph(),
                status=1,
            )

