from django.shortcuts import render, get_object_or_404, redirect
from .models import Print, Item, Comment
from .forms import CommentForm

def prints_list(request):
    prints = Print.objects.all()
    return render(request, 'prints/prints_list.html', {'prints': prints})

def prints_detail(request, pk):
    print_item = get_object_or_404(Print, pk=pk)
    comments = print_item.comments.order_by('-created_at')
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(
                print=print_item,
                name=form.cleaned_data['name'],
                comment=form.cleaned_data['comment']
            )
            form = CommentForm()
    else:
        form = CommentForm()
    return render(request, 'prints/prints_detail.html', {
        'print': print_item,
        'form': form,
        'comments': comments
    })

def cloth_bags_list(request):
    items = Item.objects.filter(category='cloth_bags')
    return render(request, 'prints/cloth_bags_list.html', {'items': items})

def mugs_list(request):
    items = Item.objects.filter(category='mugs')
    return render(request, 'prints/mugs_list.html', {'items': items})

def t_shirts_list(request):
    items = Item.objects.filter(category='t_shirts')
    return render(request, 'prints/t_shirts_list.html', {'items': items})

