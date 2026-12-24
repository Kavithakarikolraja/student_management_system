from django.db import models

# Create your models here.

class Department(models.Model):

    name = models.CharField(max_length=50)
    code = models.CharField(max_length=50,unique=True)
    creatd_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.code} - {self.name}"

class Course(models.Model):

    title = models.CharField(max_length=150)
    code = models.CharField(max_length=50,unique=True)
    department= models.ForeignKey(
        Department,
        on_delete = models.CASCADE,
        related_name="courses",
    )
    credits =  models.PositiveIntegerField(default=3)

    def __str__(self):
        return f"{self.code} - {self.title}"


class Student(models.Model):

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    city = models.CharField(max_length=100)
    department = models.ForeignKey(
            Department,
            on_delete = models.SET_NULL,
            null=True,
            blank=True,
            related_name="students",
        )
    joined_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"

