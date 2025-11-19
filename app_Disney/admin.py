# app_Disney/admin.py

from django.contrib import admin
from .models import (
    Producto, Cliente, Pedido, Categoria, Proveedor, Empleado, DetallePedido, Venta
)


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock', 'en_promocion', 'fecha_lanzamiento', 'proveedor')
    list_filter = ('categoria', 'en_promocion', 'fecha_lanzamiento', 'proveedor')
    search_fields = ('nombre', 'descripcion', 'categoria__nombre', 'proveedor__nombre')


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'correo', 'telefono', 'direccion', 'puntos_disney', 'fecha_registro')
    list_filter = ('fecha_registro', 'puntos_disney')
    search_fields = ('nombre', 'apellido', 'correo', 'telefono')
    ordering = ('apellido', 'nombre')


class DetallePedidoInline(admin.TabularInline):
    model = DetallePedido
    extra = 1
    autocomplete_fields = ('producto',)


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fecha_pedido', 'estado', 'total', 'metodo_pago')
    list_filter = ('estado', 'fecha_pedido', 'metodo_pago')
    search_fields = ('cliente__nombre', 'cliente__apellido', 'estado', 'id')
    raw_id_fields = ('cliente',)
    inlines = (DetallePedidoInline,)


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'activa', 'fecha_anadido')
    search_fields = ('nombre',)


@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono', 'email', 'fecha_registro')
    search_fields = ('nombre', 'email')


@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'puesto', 'fecha_contratado')
    search_fields = ('nombre', 'apellido', 'puesto')


@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'producto', 'fecha_venta', 'cantidad', 'total')
    search_fields = ('cliente__nombre', 'producto__nombre')