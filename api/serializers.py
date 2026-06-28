from rest_framework import serializers

from student.models import Course, StaffList, Student


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'
class StaffListSerializer(serializers.ModelSerializer):
    class Meta:
        model = StaffList
        fields = '__all__'
