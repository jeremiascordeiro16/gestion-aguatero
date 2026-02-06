from django.shortcuts import render, redirect
from django.db.models import Sum
from .models import Cliente, Entrega
from .forms import EntregaForm  # Asegurate de tener el archivo forms.py creado
from django.contrib.auth.decorators import login_required

# 1. El Panel de Control (Dashboard)
def dashboard(request):
    total_recaudado = Entrega.objects.aggregate(Sum('pago_realizado'))['pago_realizado__sum'] or 0
    bidones_en_la_calle = Cliente.objects.aggregate(Sum('deuda_envases'))['deuda_envases__sum'] or 0
    total_clientes = Cliente.objects.count()

    context = {
        'total_recaudado': total_recaudado,
        'bidones_en_la_calle': bidones_en_la_calle,
        'total_clientes': total_clientes,
    }
    return render(request, 'ventas/dashboard.html', context)

# 2. La Lista de Clientes
def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'ventas/lista_clientes.html', {'clientes': clientes})

# 3. El registro de entregas (donde se hace la magia de los bidones)
def registrar_entrega(request, cliente_id):
    cliente = Cliente.objects.get(id=cliente_id)
    if request.method == 'POST':
        form = EntregaForm(request.POST)
        if form.is_valid():
            entrega = form.save(commit=False)
            entrega.cliente = cliente
            entrega.save() # Esto dispara los cálculos automáticos
            return redirect('lista_clientes')
    else:
        form = EntregaForm(initial={'precio_unidad': 1000}) 
    
    return render(request, 'ventas/registrar_entrega.html', {'form': form, 'cliente': cliente})