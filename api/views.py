from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from .serializers import StudentSerializer, CourseSerializer ,StaffListSerializer
from student.models import Student, Course ,StaffList
from django.http import Http404
from rest_framework import generics, mixins,viewsets
from django.shortcuts import get_object_or_404
from blogs.models import Blog, Comment
from blogs.serializers import BlogSerializer, BlogWithCommentsSerializer, CommentSerializer
from student.filters import StudentFilter
from rest_framework.filters import OrderingFilter, SearchFilter
# class based view without mixins
class StudentDetailscopy(APIView):
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class SingleStudentDetailscopy(APIView):
    def get_object(self, pk):
        try:
            return Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            raise Http404
    def get(self, request, pk):
        student = self.get_object(pk)
        serializer = StudentSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self,request,pk):
        student = self.get_object(pk)
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, pk):
        student = self.get_object(pk)
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
# class based view with mixins 
class StudentDetailsMixin(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self,request):
        return self.list(request)
    def post(self,request):
        return self.create(request)
    
class SingleStudentDetailsMixin(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self,request,pk):
        return self.retrieve(request,pk)
    def put(self,request,pk):
        return self.update(request,pk)
    def delete(self,request,pk):
        return self.destroy(request,pk)
    
# class based view with GenericAPIView
class StudentDetails(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filterset_class = StudentFilter  # Add this line to enable filtering using the StudentFilter class
    filter_backends = [SearchFilter, OrderingFilter]  # Add this line to enable ordering and search
    ordering_fields = ['student_name', 'course', 'student_id', 'id']  # Add this line to specify ordering fields
    search_fields = ['student_name', 'course', 'student_id']  # Add this line to specify search fields

class SingleStudentDetails(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    lookup_field = 'pk'

# with viewsets
class StudentViewSet1(viewsets.ModelViewSet):
    def list(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    def create(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def retrieve(self, request, pk=None):
       student = get_object_or_404(Student, pk=pk)
       serializer = StudentSerializer(student)
       return Response(serializer.data, status=status.HTTP_200_OK)
    def update(self, request, pk=None):
        student = get_object_or_404(Student, pk=pk)
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def destroy(self, request, pk=None):
        student = get_object_or_404(Student, pk=pk)
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
# with modelviewset
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filterset_class = StudentFilter  # Add this line to enable filtering using the StudentFilter class
    filter_backends = [OrderingFilter, SearchFilter]  # Add this line to enable ordering and search
    ordering_fields = ['student_name', 'course', 'student_id', 'id']  # Add this line to specify ordering fields
    search_fields = ['student_name', 'course', 'student_id']  # Add this line to specify search fields

class BlogsView(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer

class CommentsView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

class BlogWithCommentsView(generics.ListAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogWithCommentsSerializer

class BlogDtailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    lookup_field = 'pk'

class CommentsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    lookup_field = 'pk'

class BlogWithCommentsDetailView(generics.RetrieveAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogWithCommentsSerializer
    lookup_field = 'pk'
class CourseData(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
class CourseDatail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    lookup_field = 'pk'
class StaffListView(generics.ListCreateAPIView):
    queryset = StaffList.objects.all()
    serializer_class = StaffListSerializer

class StaffListDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = StaffList.objects.all()
    serializer_class = StaffListSerializer
    lookup_field = 'pk'
class staffDashboard(APIView):
    def get(self,request,pk):
      print(pk)
      students = Student.objects.filter(course__staff_members__id=pk)
      serializer = StudentSerializer(students, many=True)
      return Response(serializer.data,status=status.HTTP_200_OK)