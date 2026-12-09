from django.http import HttpResponse

def home(request):
    return HttpResponse("welcome to the Home")

def about(About):
    return HttpResponse("Welcome to the About")

def contact(Contact):
    return HttpResponse("Welcome to the Contact")

def help(Help):
    return HttpResponse("Welcome to costmer Assistent")