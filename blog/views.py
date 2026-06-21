from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello!! My first Django web app is working!")

# Create your views here.
