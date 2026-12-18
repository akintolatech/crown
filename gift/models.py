from django.db import models

# Create your models here.
class Gift(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='gifts')
    coin_value = models.IntegerField()
