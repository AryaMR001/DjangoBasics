import django_filters
from .models import Student

class StudentFilter(django_filters.FilterSet):
    student_name = django_filters.CharFilter(lookup_expr='icontains')
    course = django_filters.CharFilter(lookup_expr='iexact')
    student_id = django_filters.CharFilter(lookup_expr='iexact')
    id = django_filters.RangeFilter(field_name='id')

    class Meta:
        model = Student
        fields = ['student_name', 'course', 'student_id', 'id']