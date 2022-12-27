from django.http import HttpResponse
from django.shortcuts import render
from django.contrib import messages

# Create your views here.

from home.models import Setting
from product.models import Category, Product, Images, Comment


def index(request):
    setting = Setting.objects.get(pk=1)
    context = {'setting': setting, 'page': 'home'}
    return render(request, 'index.html', context)


def about_us(request):
    setting = Setting.objects.get(pk=1)
    context = {'setting': setting, 'page': 'about_us'}
    return render(request, 'about_us.html', context)


def category(request):
    setting = Setting.objects.get(pk=1)
    context = {'setting': setting, 'page': 'category'}
    return render(request, 'category.html', context)


def blog_home(request):
    setting = Setting.objects.get(pk=1)
    context = {'setting': setting, 'page': 'blog_home'}
    return render(request, 'blog_home.html', context)


def contact(request):
    setting = Setting.objects.get(pk=1)
    context = {'setting': setting, 'page': 'contact'}
    return render(request, 'contact.html', context)


def single(request):
    setting = Setting.objects.get(pk=1)
    context = {'setting': setting, 'page': 'single'}
    return render(request, 'single.html', context)
