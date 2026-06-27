from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Employee, Education
from .serializers import EmployeeSerializer,EducationSerializer
from rest_framework import status
from rest_framework.pagination import LimitOffsetPagination

@api_view(['GET', 'POST'])
def employee_list(request):
    if request.method == 'GET':
        employees = Employee.objects.all()
        paginator = pagination()
        result_page = paginator.paginate_queryset(employees, request)
        serializer = EmployeeSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)
    elif request.method == 'POST':
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET', 'PUT', 'DELETE'])   
def employee_detail(request, pk):
    if request.method == 'GET':
        try:
            employee = Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == 'PUT':
        try:
            employee = Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = EmployeeSerializer(employee, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        try:
            employee = Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
@api_view(['GET', 'POST'])
def employee_education(request):
    if request.method == 'GET':
        education = Education.objects.all()
        paginator = pagination()
        result_page = paginator.paginate_queryset(education, request)
        serializer = EducationSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)
    elif request.method == 'POST':
        serializer = EducationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET', 'PUT', 'DELETE'])
def employee_education_detail(request, pk):
    if request.method == 'GET':
        try:
            education = Education.objects.get(pk=pk)
        except Education.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = EducationSerializer(education)
        return Response(serializer.data)
    elif request.method == 'PUT':
        try:
            education = Education.objects.get(pk=pk)
        except Education.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = EducationSerializer(education, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        try:
            education = Education.objects.get(pk=pk)
        except Education.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        education.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
@api_view(['GET'])
def single_employee_education(request, pk):
    try:
        educations = Education.objects.filter(employee_id=pk)
    except Education.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    serializer = EducationSerializer(educations, many=True)
    return Response(serializer.data)

class pagination(LimitOffsetPagination):
    default_limit = 2
    max_limit = 10