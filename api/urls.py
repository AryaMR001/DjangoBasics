from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('students', views.StudentViewSet,basename='student')

urlpatterns = [
   
#    path('students/', views.StudentDetails.as_view()), wihout viewsets
#    path('students/<int:pk>/',views.SingleStudentDetails.as_view()),
  
    path('', include(router.urls)),
    path('blogs/', views.BlogsView.as_view(), name='blogs-list'),
    path('comments/', views.CommentsView.as_view(), name='comments-list'),
    path('blogwithcomments/',views.BlogWithCommentsView.as_view(), name='blog-with-comments'),
    path('blogs/<int:pk>/', views.BlogDtailView.as_view(), name='blog-with-comments-detail'),
    path('comments/<int:pk>/', views.CommentsDetailView.as_view(), name='comments-detail'),
    path('blogwithcomments/<int:pk>/',views.BlogWithCommentsDetailView.as_view(), name='blog-with-comments-detail'),

]