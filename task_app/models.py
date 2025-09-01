from django.db import models # type: ignore

# Create your models here.
class Task(models.Model):
    name=models.CharField(max_length=200)
    title=models.CharField(max_length=200)
    password=models.CharField(max_length=200)
    description=models.TextField(200)

class Meta:
    db_table='task_db'

    def __str__(self):
        return self.name
