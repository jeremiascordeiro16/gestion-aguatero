from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    
    # Aquí llevamos el control de envases que el cliente TIENE en su poder
    # Si nos debe 5 bidones, aquí dirá 5.
    deuda_envases = models.IntegerField(default=0, verbose_name="Envases en préstamo")
    
    # Saldo de dinero (por si deja pago a cuenta o queda debiendo)
    saldo_dinero = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return self.nombre

class Entrega(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    fecha_hora = models.DateTimeField(auto_now_add=True)
    
    # Movimiento de bidones
    cantidad_llevada = models.IntegerField(default=0, help_text="Bidones llenos entregados")
    cantidad_devuelta = models.IntegerField(default=0, help_text="Bidones vacíos recibidos")
    
    # Dinero
    precio_unidad = models.DecimalField(max_digits=10, decimal_places=2)
    pago_realizado = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def save(self, *args, **kwargs):
        # Lógica automática: 
        # Si entrego 30 y me devuelven 20, la deuda del cliente sube 10.
        diferencia = self.cantidad_llevada - self.cantidad_devuelta
        self.cliente.deuda_envases += diferencia
        
        # Lógica de dinero:
        total_venta = self.cantidad_llevada * self.precio_unidad
        # Si la venta fue de 100 y pagó 80, el saldo del cliente baja 20.
        self.cliente.saldo_dinero -= (total_venta - self.pago_realizado)
        
        self.cliente.save() # Guardamos los cambios en el cliente
        super().save(*args, **kwargs) # Guardamos la entrega

    def __str__(self):
        return f"Entrega a {self.cliente.nombre} - {self.fecha_hora.date()}"