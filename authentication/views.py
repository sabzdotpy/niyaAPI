from django.shortcuts import HttpResponse



def login(request):
    return HttpResponse("You have reached the login endpoint.", status=200)

def logout(request):
    return HttpResponse("You have reached the logout endpoint.", status=200)

def register(request):
    return HttpResponse("You have reached the register endpoint.", status=200)