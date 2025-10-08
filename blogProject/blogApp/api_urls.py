from django.urls import path
from . import views

urlpatterns = [
    path('blog/', views.PostListApiView.as_view(), name='blog-list'),
    path('blog/<int:pk>/', views.PostApiView.as_view(), name='blogApi-detail')
]