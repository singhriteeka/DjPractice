from django.shortcuts import render
from datetime import datetime

# Create your views here.
class User:
    def __init__(self, name , age):
        self.name= name
        self.age= age

def home_view(request):

    return render(request,'home.html',
        context={
                 "name":"Riteeka Singh",
                 "Age":19,
                 "skill":["python",'django','React'],
                 "user":User('pooja',19),
                 "blog":{
                     "title":"django Info",
                     "author":{
                         "name":"singhriteeka",
                     },
                     "content":"<b>This is Bold</b>",
                     "created_at":datetime(2025,9,17,13,56),
                 },
                 "empty_at":None     
        })
