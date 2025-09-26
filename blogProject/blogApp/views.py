from django.shortcuts import render,redirect,get_object_or_404
from django.core.paginator import Paginator
from . import models
from django.urls import reverse, reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView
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