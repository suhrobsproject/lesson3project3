from django.db import models

# Create your models here.

job_types = (('kassir', 'Kassir'),
             ('menejer', 'Menejer'),
             ('tashuvchi', 'Tashuvchi'))

gender_choice = (('erkak', 'Erkak'),
                 ('ayol', 'Ayol'))
class Workers(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    age = models.IntegerField()
    job_type = models.CharField(max_length=30, choices=job_types, default='tanlang')
    salary = models.IntegerField()
    gender = models.CharField(max_length=10, choices=gender_choice, default='tanlang')


    class Meta:
        verbose_name = 'Ishchi'
        verbose_name_plural = 'Ishchilar'