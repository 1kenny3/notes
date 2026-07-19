from django.db import models


# Create your models here.
class Notes(models.Model):
    title = models.CharField(max_length=200)
    text = models.TextField()
    created_at = models.DateField(auto_now=True)
    is_important = models.BooleanField(default=False)

