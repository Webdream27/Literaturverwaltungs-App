from django.db import models

class Buch(models.Model):
    autor            = models.CharField(max_length=100)
    titel            = models.CharField(max_length=200)
    erscheinungsjahr = models.PositiveIntegerField()
    verlag           = models.CharField(max_length=100, blank=True)
    isbn             = models.CharField(max_length=13, blank=True)

    def __str__(self):
        return f"{self.titel} von {self.autor}"


# Create your models here.
