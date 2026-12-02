from django.shortcuts import render
# Create your views here.

def sesion(request): 
    return render(request, "sesion.html")
 
def registro(request): 
    return render(request, "registro.html")


def reportes(request): 
    return render(request, "reportes.html")



def __str__(self): 
    return self.titulo