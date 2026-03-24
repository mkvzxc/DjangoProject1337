from django.db import models


class User(models.Model):
    login = models.CharField(max_length=100)
    email = models.EmailField()
    reg_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.login