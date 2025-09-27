from django.shortcuts import render, get_object_or_404
from .models import Product, Comment
from .forms import CommentForm
from prints.models import Print
from paper_bags.models import PaperBag
from cloth_bags.models import ClothBag

def product_list(request):
    products = Product.objects.all()
    prints = Print.objects.all()
    paper_bags = PaperBag.objects.all()
    cloth_bags = ClothBag.objects.all()
    context = {
        'products': products,
        'prints': prints,
        'paper_bags': paper_bags,
        'cloth_bags': cloth_bags,
    }
    return render(request, 'products/product_list.html', context)

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    comments = product.comments.order_by('-created_at')
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(
                product=product,
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                comment=form.cleaned_data['comment']
            )
            form = CommentForm()  # إعادة تعيين النموذج بعد الإرسال
    else:
        form = CommentForm()
    return render(request, 'products/product_detail.html', {
        'product': product,
        'form': form,
        'comments': comments
    })

def prints_view(request):
    prints = Print.objects.all()
    return render(request, 'prints/prints.html', {'prints': prints})

def paper_bags_view(request):
    paper_bags = PaperBag.objects.all()
    return render(request, 'paper_bags/paper_bags.html', {'paper_bags': paper_bags})

def cloth_bags_view(request):
    cloth_bags = ClothBag.objects.all()
    return render(request, 'cloth_bags/cloth_bags.html', {'cloth_bags': cloth_bags})

def more_details(request):
    products = Product.objects.all()
    return render(request, 'more_details/more_details.html', {'products': products})

