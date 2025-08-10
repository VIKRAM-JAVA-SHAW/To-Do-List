from django.db import models

class todos(models.Model):
    text=models.TextField()

    def __str__(self):
        return self.text

class deleted(models.Model):
    texting=models.TextField()

class d(models.Model):
    n=models.TextField()
    def __str__(self):
        return self.n
# Create your models here.
