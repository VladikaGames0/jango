from django.shortcuts import render

def home(request):
    """Контроллер для домашней страницы"""
    context = {
        'title': 'Главная страница',
    }
    return render(request, 'catalog/home.html', context)

def contacts(request):
    """Контроллер для страницы контактов"""
    context = {
        'title': 'Контакты',
    }
    return render(request, 'catalog/contacts.html', context)