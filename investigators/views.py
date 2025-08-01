# investigators/views.py

from django.shortcuts import render

def home(request):
    """
    トップページを表示するビュー
    """
    return render(request, 'investigators/home.html')