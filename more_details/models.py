from django.db import models

class MoreDetail(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    image = models.ImageField(upload_to='more_details/', blank=True, null=True)

    def __str__(self):
        return self.title

class Comment(models.Model):
    more_detail = models.ForeignKey(MoreDetail, on_delete=models.CASCADE, related_name='comments')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"تعليق بواسطة {self.name} على {self.more_detail.title}"
