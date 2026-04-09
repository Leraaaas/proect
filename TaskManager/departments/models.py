from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100)
    head = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True ,  related_name='headed_departments')

    def __str__(self):
        return self.name

