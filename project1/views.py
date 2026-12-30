from django.http import HttpResponse
from django.shortcuts import render
from .models import BlogPost
from django.shortcuts import render, get_object_or_404


# Create your views here.



def home(request):
    return HttpResponse("Hello from your Django Quest app!")

def blog_list(request):

    # Fetch all blog posts from the database
    posts = BlogPost.objects.all()

    # Send the data to the HTML template
    return render(
        request,
        "project1/blog_list.html",
        {"posts": posts}
    )
    
def blog_detail(request, post_id):
     post = get_object_or_404(BlogPost, id=post_id)

     return render(
        request,
        "project1/blog_detail.html",
        {"post": post}
    )
