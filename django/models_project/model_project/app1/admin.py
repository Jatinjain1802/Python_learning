from django.contrib.admin import ModelAdmin
from app1.models import Student
from django.contrib import admin

# Register your models here.
class StudentAdmin(admin.ModelAdmin):
    list_display=['name','marks','roll_no','email','course']

admin.site.register(Student,StudentAdmin)