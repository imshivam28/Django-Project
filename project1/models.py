from django.db import models

# Create your models here.
class BlogPost(models.Model):
    # Stores the title of the blog post
    title = models.CharField(max_length=200)

    # Stores the complete blog content
    content = models.TextField()

    # Automatically stores the creation date and time
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title