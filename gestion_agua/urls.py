from django.contrib import admin
from django.urls import path, include # Agregá 'include'
from ventas.views import dashboard, lista_clientes, registrar_entrega

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')), # Esto agrega el Login/Logout
    path('', dashboard, name='dashboard'),
    path('clientes/', lista_clientes, name='lista_clientes'),
    path('entrega/<int:cliente_id>/', registrar_entrega, name='registrar_entrega'),
]