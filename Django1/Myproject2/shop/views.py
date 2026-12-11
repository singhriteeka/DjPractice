from django.shortcuts import render

# Create your views here.
def shop_view(request):
    return render(request,"shop/shop.html")
def home_view(request):
    return render(request,'landing.html')