from django.db import models

class articles(models.Model):
    title = models.CharField(max_length=30)
    date = models.DateField()
    story = models.TextField()

    def __str__(self):
        return self.title