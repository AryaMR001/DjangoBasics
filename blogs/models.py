from django.db import models

# Create your models here.
class Blog(models.Model):
    blob_title = models.CharField(max_length=100)
    blob_content = models.TextField()
    blob_created_at = models.DateTimeField(auto_now_add=True)
    blob_updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.blob_title
class Comment(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='comments')
    comment_text = models.TextField()
    comment_created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.comment_text