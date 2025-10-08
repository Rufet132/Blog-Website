from django.urls import path
from . import views
from .views import PostApiView
from django.conf import settings

app_name = "blogApp"
urlpatterns = [
    path('',views.homePage,name='homePage'),
    path('addBlog/',views.create_blog,name="create_blog"),
    path('removeBlog/',views.remove_blog,name="remove_blog"),
    path('blog/<int:pk>/',views.blogDetailView,name="blogDetail"),
    path("signup/",views.SignUpView.as_view(),name='signup'),
    path("updateContent/<int:pk>/update/",views.updateContent,name="updateContent")
]