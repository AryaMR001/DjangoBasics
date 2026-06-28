from django.db import models

class Course(models.Model):
    course_code = models.CharField(max_length=20, unique=True)
    course_name = models.CharField(max_length=100)

    def __str__(self):
        return self.course_name


class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    student_name = models.CharField(max_length=100)

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students'
    )

    year_of_study = models.IntegerField(default=1)
    duration_of_study = models.IntegerField(default=4)

    def __str__(self):
        return self.student_name
class StaffList(models.Model):
    staff_id = models.CharField(max_length=20, unique=True)
    staff_name = models.CharField(max_length=100)
    department = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='staff_members')

    def __str__(self):
        return self.staff_name