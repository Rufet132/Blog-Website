from django.shortcuts import render,redirect,get_object_or_404
from django.core.paginator import Paginator
from django.http import JsonResponse
from .models import Blogs
from . import models
from django.urls import reverse, reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView
from .serializers import blogSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status,generics
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.authentication import TokenAuthentication

# Create your views here.
def homePage(request):
    blogs = models.Blogs.objects.all().order_by('-created_at')
    paginator = Paginator(blogs, 12)
    page_number = request.GET.get('page')
    diction =  paginator.get_page(page_number)
    return render(request,"blogApp/home.html",context={"blogs":diction})

@login_required(login_url="/login")
def create_blog(request):
    if request.method == "POST":
        models.Blogs.objects.create(image=request.FILES.get("image") ,username=request.user,blog_title=request.POST["blogTitle"],text=request.POST["text"])
        return redirect(reverse('blogApp:homePage'))
    else:
        return render(request,"blogApp/addBlog.html")
    
@login_required(login_url="/login")
def remove_blog(request):
    if request.method == 'POST':
        blog_title = request.POST.get('blogTitle')
        blog_to_delete = get_object_or_404(models.Blogs,blog_title=blog_title)
        if request.user == blog_to_delete.username:
            blog_to_delete.delete()
            return redirect(reverse('blogApp:homePage'))
    
    return render(request, 'blogApp/removeBlog.html')
def blogDetailView(request,pk):
    blog_post = get_object_or_404(models.Blogs, pk=pk)
    context1 = {  
        'blog': blog_post
    }
    return render(request, 'blogApp/blogDetails.html', context=context1)

def updateContent(request,pk):
    blog_post = get_object_or_404(models.Blogs, pk=pk)

    if request.method == "POST":
        updated_text = request.POST.get('text')
        
        if updated_text:
            blog_post.text = updated_text
            blog_post.save()
            return redirect('blogApp:blogDetail', pk=blog_post.pk)
        
    return render(request, 'blogApp/updateBlog.html', {'blog': blog_post})

class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = "registration/signUp.html"
    

class PostListApiView(generics.ListCreateAPIView):
    queryset = Blogs.objects.all()
    serializer_class = blogSerializer
    
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def perform_create(self, serializer):
        serializer.save(username = self.request.user)
    '''
    def get(self,request):
        posts = Blogs.objects.all()
        postSerializer = blogSerializer(posts, many=True)
        return Response(postSerializer.data)

    def post(self,request):
        postSerializer = blogSerializer(data=request.data)
        if postSerializer.is_valid():
            postSerializer.save()
            return Response(data=postSerializer.data, status=status.HTTP_201_CREATED)
        return Response(postSerializer.errors, status=status.HTTP_400_BAD_REQUEST)
    '''


class PostApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blogs.objects.all()
    serializer_class = blogSerializer
    
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    #Update
    def perform_update(self, serializer):
        serializer.save(username=self.request.user)
    
    #Delete
    def perform_destroy(self, instance):
        instance.delete()
    '''
    def get(self,request,pk):
        post = Blogs.objects.get(pk=pk)
        postSerializer = blogSerializer(post)
        return Response(data=postSerializer.data, status=status.HTTP_200_OK)
    def put(self,request,pk):
        post = Blogs.objects.get(pk=pk)
        postSerializer = blogSerializer(post, data=request.data)
        if postSerializer.is_valid():
            postSerializer.save()
            return Response(data=postSerializer.data, status=status.HTTP_202_ACCEPTED)
        return Response(postSerializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self,request,pk):
        post = Blogs.objects.get(pk=pk)
        post.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    '''