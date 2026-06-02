from django.db import models


class Equip(models.Model):
    nom = models.CharField(max_length=100)
    fabricant_motor = models.CharField(max_length=100)
    cap_equip = models.CharField(max_length=100)

    def __str__(self):
        return self.nom


class Pilot(models.Model):
    nom = models.CharField(max_length=100)
    data_naixement = models.DateField()
    nacionalitat = models.CharField(max_length=50)
    grans_premis_guanyats = models.IntegerField(default=0)

    equip = models.ForeignKey(
        Equip,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.nom