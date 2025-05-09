from django.db import models
# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    memo = models.TextField(blank=True, null=True)
    pub_date = models.DateTimeField('date', auto_now_add=True)
    def __str__(self):
        return self.name