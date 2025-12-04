from django.contrib import admin

from .models import ContactSubmission
from .models import Student
admin.site.register(ContactSubmission)
admin.site.register(Student)

# Register your models here.