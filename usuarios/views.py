from django.shortcuts import render, redirect
from .models import Usuario


def crear_usuario(request):
    error = None

    if request.method == 'POST':
        nombre = request.POST.get('nombre_usuario', '').strip()

        # ✅ Validación backend
        if not nombre:
            error = "El nombre de usuario no puede estar vacío."
        else:
            Usuario.objects.create(nombre_usuario=nombre)
            return redirect('crear_usuario')  # PRG pattern

    # ✅ Lista de usuarios
    usuarios = Usuario.objects.all().order_by('id')

    return render(
        request,
        'usuarios/formulario.html',
        {
            'usuarios': usuarios,
            'error': error
        }
    )
