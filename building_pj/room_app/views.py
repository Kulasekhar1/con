from django.shortcuts import render

def fun(request):
    return render(request,'room_app/index.html')

