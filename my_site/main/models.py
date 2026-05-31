from django.db import models


class Table(models.Model):
    text=models.TextField('Заявка')

    class Meta():
        verbose_name='Заявка'
        verbose_name_plural='Заявки'

# Create your models here.
