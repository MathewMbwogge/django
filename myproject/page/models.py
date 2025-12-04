from django.db import models
class ContactSubmission(models.Model):
    name =models.CharField(max_length=80)
    email = models.EmailField()
    message = models.TextField()
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Student(models.Model):
    name =models.CharField(max_length=150)
    studentid = models.IntegerField
    date_of_birth = models.DateField
    is_enrolled = models.TextField(null=True)

# Create your models here.
