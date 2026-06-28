from django.contrib import admin
from .models import StaffList, Student, Course


admin.site.register(Student)
admin.site.register(Course)
admin.site.register(StaffList)
