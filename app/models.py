from django.db import models

class Stats(models.Model):
    clients = models.IntegerField(default=232)
    projects = models.IntegerField(default=521)
    hours_of_support = models.IntegerField(default=1453)
    workers = models.IntegerField(default=32)
    image = models.ImageField(upload_to='img/', blank=True, null=True)