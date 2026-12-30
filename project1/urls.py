from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    
     # New blog page
    path("blog/", views.blog_list, name="blog_list"),

]