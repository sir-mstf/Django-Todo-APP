from django.db import models
from django.utils import timezone
from accounts.models import User

# Create your models here.


class Todo(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    # image = models.ImageField(upload_to='images/')
    status = models.CharField(choices=(('pending', 'Pending'), ('in_progress', 'In Progress', ),
                                       ('done', 'Done'), ('failed', 'Failed')), max_length=30)
    start_date_time = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title


