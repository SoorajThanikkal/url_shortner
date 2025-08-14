from django.shortcuts import render, redirect, get_object_or_404
from .models import URL
from django.http import HttpResponse

def home(request):
    if request.method == "POST":
        original_url = request.POST.get("original_url")
        if original_url:
            url_obj, created = URL.objects.get_or_create(original_url=original_url)
            short_url = request.build_absolute_uri(f"/{url_obj.short_code}")
            return render(request, "index.html", {"short_url": short_url})
    return render(request, "index.html")

def redirect_url(request, code):
    url_obj = get_object_or_404(URL, short_code=code)
    return redirect(url_obj.original_url)
