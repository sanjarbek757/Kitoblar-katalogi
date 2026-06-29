from django.shortcuts import render, redirect
from .forms import BookForm
from .models import book

# Create your views here.

def home(request):
    search = request.GET.get('search', '')
    books = book.objects.all().order_by('year')

    if search:
        books = books.filter(title__icontains=search)

    context = {
        'books': books,
        'count': books.count(),
        'search': search,
    }

    return render(request, 'index.html', context)


def add_book(request):
    form = BookForm()
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book.objects.create(**form.cleaned_data)
            return render(request, 'success.html')
    data = {'form': form}
    return render(request, 'add_book.html', data)