from django.db import models

class ClothBag(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    image = models.ImageField(upload_to='cloth_bags/', blank=True, null=True)

    def __str__(self):
        return self.name

class Comment(models.Model):
    cloth_bag = models.ForeignKey(ClothBag, on_delete=models.CASCADE, related_name='comments')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"تعليق بواسطة {self.name} على {self.cloth_bag.name}"
