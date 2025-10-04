from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Count
from django.utils import timezone
from datetime import datetime
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Evento, Usuario, RegistroEvento
from .forms import EventoForm, UsuarioForm, RegistroEventoForm
from django.urls import reverse

# CREATE operations
@login_required
def crear_evento(request):
    if request.method == 'POST':
        form = EventoForm(request.POST)
        if form.is_valid():
            evento = form.save()
            messages.success(request, 'Evento creado exitosamente.')
            return redirect('detalle_evento', id=evento.id)
    else:
        form = EventoForm()
    return render(request, 'eventos/crear_evento.html', {'form': form})

def registrar_usuario_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            RegistroEvento.objects.create(usuario=usuario, evento=evento)
            messages.success(request, 'Registro exitoso al evento.')
            return redirect('detalle_evento', id=evento_id)
    else:
        form = UsuarioForm()
    return render(request, 'eventos/registrar_usuario.html', {
        'form': form,
        'evento': evento
    })

# READ operations
def lista_eventos(request):
    eventos = Evento.objects.all().order_by('fecha')
    eventos_con_participantes = eventos.annotate(num_participantes=Count('registros'))
    return render(request, 'eventos/lista_eventos.html', {
        'eventos': eventos_con_participantes
    })

def detalle_evento(request, id):
    evento = get_object_or_404(Evento, id=id)
    participantes = Usuario.objects.filter(registros__evento=evento)
    num_participantes = participantes.count()
    return render(request, 'eventos/detalle_evento.html', {
        'evento': evento,
        'participantes': participantes,
        'num_participantes': num_participantes
    })

def eventos_mes(request):
    mes_actual = timezone.now().month
    eventos_este_mes = Evento.objects.filter(fecha__month=mes_actual)
    return render(request, 'eventos/eventos_mes.html', {
        'eventos': eventos_este_mes,
        'mes': mes_actual
    })

def usuarios_activos(request):
    usuarios_por_participacion = Usuario.objects.annotate(
        num_eventos=Count('registros')
    ).order_by('-num_eventos')[:10]
    return render(request, 'eventos/usuarios_activos.html', {
        'usuarios': usuarios_por_participacion
    })

def eventos_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, id=usuario_id)
    eventos_organizados = Evento.objects.filter(organizador=usuario)
    eventos_participando = Evento.objects.filter(registros__usuario=usuario)
    return render(request, 'eventos/eventos_usuario.html', {
        'usuario': usuario,
        'eventos_organizados': eventos_organizados,
        'eventos_participando': eventos_participando
    })

# UPDATE operations
@login_required
def editar_evento(request, id):
    evento = get_object_or_404(Evento, id=id)
    if request.method == 'POST':
        form = EventoForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento actualizado exitosamente.')
            return redirect('detalle_evento', id=evento.id)
    else:
        form = EventoForm(instance=evento)
    return render(request, 'eventos/editar_evento.html', {
        'form': form,
        'evento': evento
    })

@login_required
def editar_registro(request, registro_id):
    registro = get_object_or_404(RegistroEvento, id=registro_id)
    if request.method == 'POST':
        form = RegistroEventoForm(request.POST, instance=registro)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registro actualizado exitosamente.')
            return redirect('detalle_evento', id=registro.evento.id)
    else:
        form = RegistroEventoForm(instance=registro)
    return render(request, 'eventos/editar_registro.html', {
        'form': form,
        'registro': registro
    })

# DELETE operations
@login_required
def eliminar_evento(request, id):
    evento = get_object_or_404(Evento, id=id)
    if request.method == 'POST':
        evento.delete()
        messages.success(request, 'Evento eliminado exitosamente.')
        return redirect('lista_eventos')
    return render(request, 'eventos/eliminar_evento.html', {
        'evento': evento
    })

@login_required
def eliminar_registro(request, registro_id):
    registro = get_object_or_404(RegistroEvento, id=registro_id)
    if request.method == 'POST':
        evento_id = registro.evento.id
        registro.delete()
        messages.success(request, 'Registro eliminado exitosamente.')
        return redirect('detalle_evento', id=evento_id)
    return render(request, 'eventos/eliminar_registro.html', {
        'registro': registro
    })
