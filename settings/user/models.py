from django.db import models

# Create your models here.

class BookModel(models.Model):
    book_id = models.AutoField(primary_key=True)
    book_name = models.CharField(max_length=222)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)
    address = models.CharField(max_length=229)




class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name
