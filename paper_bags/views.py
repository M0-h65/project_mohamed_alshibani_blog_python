from django.shortcuts import render, get_object_or_404, redirect
from .models import PaperBag, Comment
from .forms import CommentForm

def paper_bags_list(request):
    paper_bags = PaperBag.objects.all()
    return render(request, 'paper_bags/paper_bags_list.html', {'paper_bags': paper_bags})

def paper_bags_detail(request, pk):
    paper_bag = get_object_or_404(PaperBag, pk=pk)
    comments = paper_bag.comments.order_by('-created_at')
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(
                paper_bag=paper_bag,
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                comment=form.cleaned_data['comment']
            )
            form = CommentForm()
    else:
        form = CommentForm()
    return render(request, 'paper_bags/paper_bags_detail.html', {
        'paper_bag': paper_bag,
        'form': form,
        'comments': comments
    })
