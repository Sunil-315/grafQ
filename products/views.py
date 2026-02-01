from django.shortcuts import render, get_object_or_404
from django.core.cache import cache
from .models import EBook


def home_view(request):
    """Render the homepage"""
    return render(request, 'home.html')


def product_list_view(request):
    """Display all ebooks with cached thumbnails"""
    # Try to get ebooks from cache
    ebooks = cache.get('ebooks_list')
    
    if ebooks is None:
        # Cache miss - fetch from database and cache for 5 minutes
        ebooks = list(EBook.objects.all().values(
            'pk', 'title', 'author', 'price', 'thumbnail'
        ))
        cache.set('ebooks_list', ebooks, timeout=300)  # 5 minutes
    
    return render(request, 'product_list.html', {'ebooks': ebooks})


def product_detail_view(request, pk):
    """Display single ebook details with preview"""
    ebook = get_object_or_404(EBook, pk=pk)
    return render(request, 'product_detail.html', {'ebook': ebook})
