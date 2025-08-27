from django.db import models

# Create your models here.
class BookRecord(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=20)
    publish_date = models.DateField()
    genre = models.CharField(max_length=150)
    date_added = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title