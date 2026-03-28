from django.http import HttpResponse

def saludo(request): #Primera vista que devuelve una respuesta con el texto indicado

    return HttpResponse("Hello world")

def despedida(request):
    return HttpResponse("Bye")