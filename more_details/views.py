from django.shortcuts import render, get_object_or_404
from .models import MoreDetail, Comment
from .forms import CommentForm

def more_details_list(request):
    more_details = MoreDetail.objects.all()
    return render(request, 'more_details/more_details.html', {'more_details': more_details})

def more_details_detail(request, pk):
    more_detail = get_object_or_404(MoreDetail, pk=pk)
    comments = more_detail.comments.order_by('-created_at')
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(
                more_detail=more_detail,
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                comment=form.cleaned_data['comment']
            )
            form = CommentForm()
    else:
        form = CommentForm()
    return render(request, 'more_details/more_details_detail.html', {
        'more_detail': more_detail,
        'form': form,
        'comments': comments
    })


