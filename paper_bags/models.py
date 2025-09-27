from django.db import models

class PaperBag(models.Model):
	name = models.CharField(max_length=100)
	description = models.TextField(blank=True)
	price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
	image = models.ImageField(upload_to='paper_bags/', blank=True, null=True)

	def __str__(self):
		return self.name

class Print(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    image = models.ImageField(upload_to='prints/', blank=True, null=True)

    def __str__(self):
        return self.name

class Comment(models.Model):
    paper_bag = models.ForeignKey(PaperBag, on_delete=models.CASCADE, related_name='comments')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"تعليق بواسطة {self.name} على {self.paper_bag.name}"
