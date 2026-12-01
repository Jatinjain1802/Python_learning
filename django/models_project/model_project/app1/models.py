from django.db import models

COURSE=[
    ('p','Python'),
    ('js','JAVASCRIT'),
    ('MN','MERN'),
    ('dj','django')
]

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(null=False)
    marks=models.FloatField(null=False)
    roll_no=models.IntegerField(unique=True)
    email = models.EmailField(null=True)
    course=models.CharField(max_length=100,choices=COURSE)
    
    def __str__(self):
        return self.name     