from django.urls import path
from .views import employee_education_detail, employee_list, employee_detail , employee_education , single_employee_education
urlpatterns = [
    path('', employee_list),
    path('<int:pk>/', employee_detail),
    path('education/', employee_education),
    path('education/<int:pk>/', employee_education_detail),
    path('education/singleempdata/<int:pk>/', single_employee_education),

]