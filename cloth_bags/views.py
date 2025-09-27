from django.shortcuts import render, get_object_or_404, redirect
from .models import ClothBag, Comment
from .forms import CommentForm

def cloth_bags_list(request):
    cloth_bags = ClothBag.objects.all()
    return render(request, 'cloth_bags/cloth_bags_list.html', {'cloth_bags': cloth_bags})

def cloth_bags_detail(request, pk):
    cloth_bag = get_object_or_404(ClothBag, pk=pk)
    comments = cloth_bag.comments.order_by('-created_at')
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(
                cloth_bag=cloth_bag,
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                comment=form.cleaned_data['comment']
            )
            form = CommentForm()
    else:
        form = CommentForm()
    return render(request, 'cloth_bags/cloth_bags_detail.html', {
        'cloth_bag': cloth_bag,
        'form': form,
        'comments': comments
    })
