from django.db import models

class Book(models.Model):
    nom = models.CharField(max_length=100)
    muallif = models.CharField(max_length=100)
    narx = models.IntegerField()
    yil = models.IntegerField()

    def __str__(self):
        return self.nom