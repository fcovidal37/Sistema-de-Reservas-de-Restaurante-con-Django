from django.shortcuts import render, redirect, get_object_or_404
# Desactivar por mientras
## from django.http import HttpResponse
from .models import Reserva

# Create your views here.

# Vista simple de página de inicio


def lista_reservas(request):
    reservas = Reserva.objects.all().order_by('-fecha')
    return render(request, 'restaurante/lista.html', {'reservas':reservas})

def nueva_reserva(request):
    if request.method == "POST":
        nombre = request.POST.get('nombre_cliente')
        fecha = request.POST.get('fecha')
        hora = request.POST.get('hora')
        personas = request.POST.get('personas')
        Reserva.objects.create(
            nombre_cliente=nombre,
            fecha=fecha,
            hora=hora,
            personas=personas
        )
        return redirect('lista_reservas')
    return render(request, 'restaurante/nueva.html')

def cancelar_reserva(request, id):
    reserva = get_object_or_404(Reserva, id=id)
    reserva.delete()
    return redirect('lista_reservas')





# QUIZAS CORTAR EL RESTO



# Vista about o información
#def about(request):
#    return HttpResponse("""
#        <h1>Acerca de</h1>
#        <p>Esta es una aplicación para gestionar reservas en restaurantes.</p>
#        <a href="/restaurante/">Volver al inicio</a>
#    """)

# Vista de lista de restaurantes (puedes expandirla después)
#def lista_restaurante(request):
#    return HttpResponse("""
#        <h1>Lista de Restaurantes</h1>
#        <ul>
#            <li>Restaurante 1</li>
#            <li>Restaurante 2</li>
#            <li>Restaurante 3</li>
#        </ul>
#        <a href="/restaurante/">Volver al inicio</a>
#    """)

