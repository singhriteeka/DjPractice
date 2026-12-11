from django.shortcuts import render
from datetime import datetime

# Create your views here.
def blog_details(request):
    
    blogs =[
        {"title":"django basic","is_featured":True,"author":"riteekasingh"},
        {"title":"django advanced","is_featured":False,"author":""},
        {"title":"django framework","is_featured":False,"author":"tapu naik"},
        ]
       
    context ={
        "blogs":blogs,
        "today":datetime.now(),
        "html_code":"<h1>Welcome to My Blogs</h1>",
    
    }
    return render(request, "blog/blog.html", context)