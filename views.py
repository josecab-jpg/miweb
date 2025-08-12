from django.shortcuts import render
from.models import alumno

# Create your views here.
def index(request):
    alumnos = alumno.objects.all()
    print('alumno')
    print(alumnos)
    return render(request, "index.html",{'alumnos':alumnos})
def pagina1(request):
    return render(request, "pagina1.html")
def pagina2(request):
    return render(request, "pagina2.html")