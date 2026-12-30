from django.http import HttpResponse
from django.shortcuts import render
from .models import BlogPost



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
