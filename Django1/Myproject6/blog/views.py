from django.shortcuts import render
from datetime import datetime

# Create your views here.
def blog_details(request):
    post ={
        "title":"My second templates post",
        "description":"Django is a high-level python web framework",
        "author":None,
        "created_At":datetime(2025,8,19,10,30),
        "comments_count":7,
        "tags":['django','python','web development'],
        "numbers":7,
        "price":100,
    }
    return render(request,"blog/blog_details.html",{"post":post})
