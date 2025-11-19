# app_Disney/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto, Cliente, Pedido, DetallePedido, Categoria, Proveedor, Empleado, Venta
from datetime import date # Importa date para fecha_lanzamiento en Producto, etc.

def inicio_disneystore(request):
    return render(request, 'app_Disney/inicio.html')

def agregar_productos(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        categoria_val = request.POST.get('categoria')
        descripcion = request.POST['descripcion']
        precio = request.POST['precio']
        stock = request.POST['stock']
        # Usamos date.today() como valor por defecto si no se proporciona, o asumimos un campo de entrada de fecha
        fecha_lanzamiento = request.POST.get('fecha_lanzamiento', date.today())
        en_promocion = request.POST.get('en_promocion') == 'on' # Checkbox
        imagen = request.FILES.get('imagen') # Para manejar la carga de imágenes

        # Resolver categoria: si se paso un id, usarlo; sino, crear/obtener por nombre
        categoria_obj = None
        if categoria_val:
            # intentar por id
            try:
                categoria_obj = Categoria.objects.get(pk=int(categoria_val))
            except Exception:
                # si no es id, buscar por nombre o crear
                categoria_obj, _ = Categoria.objects.get_or_create(nombre=categoria_val)

        Producto.objects.create(
            nombre=nombre,
            categoria=categoria_obj,
            descripcion=descripcion,
            precio=precio,
            stock=stock,
            fecha_lanzamiento=fecha_lanzamiento,
            en_promocion=en_promocion,
            imagen=imagen
        )
        return redirect('ver_productos')
    return render(request, 'app_Disney/productos/agregar_productos.html')

def ver_productos(request):
    productos = Producto.objects.all()
    return render(request, 'app_Disney/productos/ver_productos.html', {'productos': productos})

def actualizar_productos(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.nombre = request.POST['nombre']
        categoria_val = request.POST.get('categoria')
        if categoria_val:
            try:
                categoria_obj = Categoria.objects.get(pk=int(categoria_val))
            except Exception:
                categoria_obj, _ = Categoria.objects.get_or_create(nombre=categoria_val)
            producto.categoria = categoria_obj
        producto.descripcion = request.POST['descripcion']
        producto.precio = request.POST['precio']
        producto.stock = request.POST['stock']
        producto.fecha_lanzamiento = request.POST.get('fecha_lanzamiento', producto.fecha_lanzamiento)
        producto.en_promocion = request.POST.get('en_promocion') == 'on'
        
        # Manejar la actualización de la imagen
        if 'imagen' in request.FILES:
            producto.imagen = request.FILES['imagen']

        producto.save()
        return redirect('ver_productos')
    return render(request, 'app_Disney/productos/actualizar_productos.html', {'producto': producto})
   


# En Django, la función de actualización se suele usar para "mostrar el formulario de edición"
# y "procesar el envío del formulario". El nombre `realizar_actualizacion_productos`
# podría ser redundante si `actualizar_productos` ya maneja ambos.
# Por simplicidad, unificaremos en `actualizar_productos` el mostrar el formulario y procesar la actualización.
# Si prefieres una función separada para procesar, podríamos hacer esto:
# def realizar_actualizacion_productos(request, pk):
#     producto = get_object_or_404(Producto, pk=pk)
#     if request.method == 'POST':
#         # Lógica de actualización
#         producto.save()
#         return redirect('ver_productos')
#     return redirect('actualizar_productos', pk=pk) # Redirige de vuelta al formulario si no es POST válido o para mostrarlo

def borrar_productos(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST': # Confirmación de borrado
        producto.delete()
        return redirect('ver_productos')
    return render(request, 'app_Disney/productos/borrar_productos.html', {'producto': producto})

# ======================
# FUNCIONES PARA CLIENTES
# ======================

def agregar_cliente(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        apellido = request.POST['apellido']
        correo = request.POST['correo']
        telefono = request.POST.get('telefono', '') # Usar .get para campos opcionales
        direccion = request.POST.get('direccion', '') # Usar .get para campos opcionales
        puntos_disney = request.POST.get('puntos_disney', 0) # Si no se envía, 0

        Cliente.objects.create(
            nombre=nombre,
            apellido=apellido,
            correo=correo,
            telefono=telefono,
            direccion=direccion,
            puntos_disney=puntos_disney
        )
        return redirect('ver_clientes')
    return render(request, 'app_Disney/clientes/agregar_clientes.html')


def ver_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'app_Disney/clientes/ver_clientes.html', {'clientes': clientes})


def actualizar_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        cliente.nombre = request.POST['nombre']
        cliente.apellido = request.POST['apellido']
        cliente.correo = request.POST['correo']
        cliente.telefono = request.POST.get('telefono', '')
        cliente.direccion = request.POST.get('direccion', '')
        cliente.puntos_disney = request.POST.get('puntos_disney', cliente.puntos_disney)
        cliente.save()
        return redirect('ver_clientes')
    return render(request, 'app_Disney/clientes/actualizar_clientes.html', {'cliente': cliente})


def borrar_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST': # Confirmación de borrado
        cliente.delete()
        return redirect('ver_clientes')
    return render(request, 'app_Disney/clientes/borrar_clientes.html', {'cliente': cliente})

# ... (Funciones de Producto y Cliente existentes)

# ======================
# FUNCIONES PARA PEDIDOS
# ======================

def agregar_pedido(request):
    clientes = Cliente.objects.all()
    productos = Producto.objects.all()
    
    if request.method == 'POST':
        cliente_id = request.POST['cliente']
        productos_seleccionados_ids = request.POST.getlist('productos') # getlist para múltiples selecciones
        # ahora esperamos cantidades opcionales en el formulario con nombre cantidad_<producto_id>
        estado = request.POST.get('estado', 'Pendiente')
        metodo_pago = request.POST.get('metodo_pago', '')
        direccion_envio = request.POST.get('direccion_envio', '')

        cliente = get_object_or_404(Cliente, pk=cliente_id)

        # Crear el pedido sin total (se recalculará a partir de los detalles)
        pedido = Pedido.objects.create(
            cliente=cliente,
            estado=estado,
            metodo_pago=metodo_pago,
            direccion_envio=direccion_envio
        )

        total_acumulado = 0.0
        # Crear DetallePedido por cada producto seleccionado
        if productos_seleccionados_ids:
            for pid in productos_seleccionados_ids:
                producto = Producto.objects.filter(pk=pid).first()
                if not producto:
                    continue
                cantidad = int(request.POST.get(f'cantidad_{pid}', 1))
                precio_unitario = float(request.POST.get(f'precio_{pid}', producto.precio))
                detalle = DetallePedido.objects.create(
                    pedido=pedido,
                    producto=producto,
                    cantidad=cantidad,
                    precio_unitario=precio_unitario
                )
                total_acumulado += cantidad * precio_unitario

        # Actualizar total del pedido
        pedido.total = total_acumulado
        pedido.save()

        return redirect('ver_pedidos') # Redirige a la lista de pedidos
    
    return render(request, 'app_Disney/pedidos/agregar_pedido.html', {
        'clientes': clientes,
        'productos': productos,
        'estados': Pedido.estado.field.choices, # Para el combobox de estados
    })


def ver_pedidos(request):
    pedidos = Pedido.objects.all()
    return render(request, 'app_Disney/pedidos/ver_pedidos.html', {'pedidos': pedidos})


def actualizar_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    clientes = Cliente.objects.all()
    productos = Producto.objects.all()
    
    if request.method == 'POST':
        cliente_id = request.POST['cliente']
        productos_seleccionados_ids = request.POST.getlist('productos')
        estado = request.POST.get('estado', 'Pendiente')
        metodo_pago = request.POST.get('metodo_pago', '')
        direccion_envio = request.POST.get('direccion_envio', '')

        pedido.cliente = get_object_or_404(Cliente, pk=cliente_id)
        pedido.estado = estado
        pedido.metodo_pago = metodo_pago
        pedido.direccion_envio = direccion_envio

        # Borrar detalles previos y crear los nuevos basados en el formulario
        pedido.detalles.all().delete()
        total_acumulado = 0.0
        if productos_seleccionados_ids:
            for pid in productos_seleccionados_ids:
                producto = Producto.objects.filter(pk=pid).first()
                if not producto:
                    continue
                cantidad = int(request.POST.get(f'cantidad_{pid}', 1))
                precio_unitario = float(request.POST.get(f'precio_{pid}', producto.precio))
                DetallePedido.objects.create(
                    pedido=pedido,
                    producto=producto,
                    cantidad=cantidad,
                    precio_unitario=precio_unitario
                )
                total_acumulado += cantidad * precio_unitario

        pedido.total = total_acumulado
        pedido.save()
        return redirect('ver_pedidos')
        return redirect('ver_pedidos')
    
    return render(request, 'app_Disney/pedidos/actualizar_pedido.html', {
        'pedido': pedido,
        'clientes': clientes,
        'productos': productos,
        'estados': Pedido.estado.field.choices,
        'productos_en_pedido_ids': [d.producto.id for d in pedido.detalles.all()], # Para pre-seleccionar en el form
        'cantidades_en_pedido': {d.producto.id: d.cantidad for d in pedido.detalles.all()}
    })


def borrar_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    if request.method == 'POST': # Confirmación de borrado
        pedido.delete()
        return redirect('ver_pedidos')
    return render(request, 'app_Disney/pedidos/borrar_pedido.html', {'pedido': pedido})


# ======================
# VISTAS PARA CATEGORIAS
# ======================
def agregar_categoria(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion', '')
        if nombre:
            Categoria.objects.create(nombre=nombre, descripcion=descripcion)
            return redirect('ver_categorias')
    return render(request, 'app_Disney/categorias/agregar_categoria.html')


def ver_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'app_Disney/categorias/ver_categorias.html', {'categorias': categorias})


def actualizar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        categoria.nombre = request.POST.get('nombre', categoria.nombre)
        categoria.descripcion = request.POST.get('descripcion', categoria.descripcion)
        categoria.activa = bool(request.POST.get('activa', categoria.activa))
        categoria.save()
        return redirect('ver_categorias')
    return render(request, 'app_Disney/categorias/actualizar_categoria.html', {'categoria': categoria})


def borrar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        categoria.delete()
        return redirect('ver_categorias')
    return render(request, 'app_Disney/categorias/borrar_categoria.html', {'categoria': categoria})


# ======================
# VISTAS PARA PROVEEDORES
# ======================
def agregar_proveedor(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        telefono = request.POST.get('telefono', '')
        email = request.POST.get('email', '')
        direccion = request.POST.get('direccion', '')
        if nombre:
            Proveedor.objects.create(nombre=nombre, telefono=telefono, email=email, direccion=direccion)
            return redirect('ver_proveedores')
    return render(request, 'app_Disney/proveedores/agregar_proveedor.html')


def ver_proveedores(request):
    proveedores = Proveedor.objects.all()
    return render(request, 'app_Disney/proveedores/ver_proveedores.html', {'proveedores': proveedores})


def actualizar_proveedor(request, pk):
    prov = get_object_or_404(Proveedor, pk=pk)
    if request.method == 'POST':
        prov.nombre = request.POST.get('nombre', prov.nombre)
        prov.telefono = request.POST.get('telefono', prov.telefono)
        prov.email = request.POST.get('email', prov.email)
        prov.direccion = request.POST.get('direccion', prov.direccion)
        prov.save()
        return redirect('ver_proveedores')
    return render(request, 'app_Disney/proveedores/actualizar_proveedor.html', {'proveedor': prov})


def borrar_proveedor(request, pk):
    prov = get_object_or_404(Proveedor, pk=pk)
    if request.method == 'POST':
        prov.delete()
        return redirect('ver_proveedores')
    return render(request, 'app_Disney/proveedores/borrar_proveedor.html', {'proveedor': prov})


# ======================
# VISTAS PARA EMPLEADOS
# ======================
def agregar_empleado(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        puesto = request.POST.get('puesto', '')
        fecha_contratado = request.POST.get('fecha_contratado')
        if nombre and apellido and fecha_contratado:
            Empleado.objects.create(nombre=nombre, apellido=apellido, puesto=puesto, fecha_contratado=fecha_contratado)
            return redirect('ver_empleados')
    return render(request, 'app_Disney/empleados/agregar_empleado.html')


def ver_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, 'app_Disney/empleados/ver_empleados.html', {'empleados': empleados})


def actualizar_empleado(request, pk):
    emp = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        emp.nombre = request.POST.get('nombre', emp.nombre)
        emp.apellido = request.POST.get('apellido', emp.apellido)
        emp.puesto = request.POST.get('puesto', emp.puesto)
        emp.fecha_contratado = request.POST.get('fecha_contratado', emp.fecha_contratado)
        emp.save()
        return redirect('ver_empleados')
    return render(request, 'app_Disney/empleados/actualizar_empleado.html', {'empleado': emp})


def borrar_empleado(request, pk):
    emp = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        emp.delete()
        return redirect('ver_empleados')
    return render(request, 'app_Disney/empleados/borrar_empleado.html', {'empleado': emp})


# ======================
# VISTAS PARA VENTAS
# ======================
def agregar_venta(request):
    clientes = Cliente.objects.all()
    productos = Producto.objects.all()
    if request.method == 'POST':
        cliente_id = request.POST.get('cliente')
        producto_id = request.POST.get('producto')
        cantidad = int(request.POST.get('cantidad', 1))
        cliente = Cliente.objects.filter(pk=cliente_id).first()
        producto = Producto.objects.filter(pk=producto_id).first()
        total = 0.0
        if producto:
            total = cantidad * float(producto.precio)
        Venta.objects.create(cliente=cliente, producto=producto, cantidad=cantidad, total=total)
        return redirect('ver_ventas')
    return render(request, 'app_Disney/ventas/agregar_venta.html', {'clientes': clientes, 'productos': productos})


def ver_ventas(request):
    ventas = Venta.objects.all()
    return render(request, 'app_Disney/ventas/ver_ventas.html', {'ventas': ventas})


def actualizar_venta(request, pk):
    venta = get_object_or_404(Venta, pk=pk)
    if request.method == 'POST':
        cliente_id = request.POST.get('cliente')
        if cliente_id:
            venta.cliente = Cliente.objects.filter(pk=cliente_id).first()
        cantidad = int(request.POST.get('cantidad', venta.cantidad))
        venta.cantidad = cantidad
        venta.total = float(request.POST.get('total', venta.total))
        venta.save()
        return redirect('ver_ventas')
    clientes = Cliente.objects.all()
    return render(request, 'app_Disney/ventas/actualizar_venta.html', {'venta': venta, 'clientes': clientes})


def borrar_venta(request, pk):
    venta = get_object_or_404(Venta, pk=pk)
    if request.method == 'POST':
        venta.delete()
        return redirect('ver_ventas')
    return render(request, 'app_Disney/ventas/borrar_venta.html', {'venta': venta})
