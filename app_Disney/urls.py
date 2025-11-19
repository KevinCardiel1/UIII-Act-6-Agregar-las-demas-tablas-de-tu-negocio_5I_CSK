# app_Disney/urls.py

from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Rutas generales
    path('', views.inicio_disneystore, name='inicio_disneystore'),

    # Rutas para Productos
    path('productos/agregar/', views.agregar_productos, name='agregar_productos'),
    path('productos/', views.ver_productos, name='ver_productos'),
    path('productos/actualizar/<int:pk>/', views.actualizar_productos, name='actualizar_productos'),
    path('productos/borrar/<int:pk>/', views.borrar_productos, name='borrar_productos'),

    # Rutas para Clientes
    path('clientes/agregar/', views.agregar_cliente, name='agregar_cliente'),
    path('clientes/', views.ver_clientes, name='ver_clientes'),
    path('clientes/actualizar/<int:pk>/', views.actualizar_cliente, name='actualizar_cliente'),
    path('clientes/borrar/<int:pk>/', views.borrar_cliente, name='borrar_cliente'),

    # Rutas para Pedidos
    path('pedidos/agregar/', views.agregar_pedido, name='agregar_pedido'),
    path('pedidos/', views.ver_pedidos, name='ver_pedidos'),
    path('pedidos/actualizar/<int:pk>/', views.actualizar_pedido, name='actualizar_pedido'),
    path('pedidos/borrar/<int:pk>/', views.borrar_pedido, name='borrar_pedido'),

    # Rutas para Categorias, Proveedores, Empleados, Ventas
    path('categorias/agregar/', views.agregar_categoria, name='agregar_categoria'),
    path('categorias/', views.ver_categorias, name='ver_categorias'),
    path('categorias/actualizar/<int:pk>/', views.actualizar_categoria, name='actualizar_categoria'),
    path('categorias/borrar/<int:pk>/', views.borrar_categoria, name='borrar_categoria'),

    path('proveedores/agregar/', views.agregar_proveedor, name='agregar_proveedor'),
    path('proveedores/', views.ver_proveedores, name='ver_proveedores'),
    path('proveedores/actualizar/<int:pk>/', views.actualizar_proveedor, name='actualizar_proveedor'),
    path('proveedores/borrar/<int:pk>/', views.borrar_proveedor, name='borrar_proveedor'),

    path('empleados/agregar/', views.agregar_empleado, name='agregar_empleado'),
    path('empleados/', views.ver_empleados, name='ver_empleados'),
    path('empleados/actualizar/<int:pk>/', views.actualizar_empleado, name='actualizar_empleado'),
    path('empleados/borrar/<int:pk>/', views.borrar_empleado, name='borrar_empleado'),

    path('ventas/agregar/', views.agregar_venta, name='agregar_venta'),
    path('ventas/', views.ver_ventas, name='ver_ventas'),
    path('ventas/actualizar/<int:pk>/', views.actualizar_venta, name='actualizar_venta'),
    path('ventas/borrar/<int:pk>/', views.borrar_venta, name='borrar_venta'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)