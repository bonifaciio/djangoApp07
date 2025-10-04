from django.urls import path
from . import views

urlpatterns = [
    # CREATE
    path('crear/', views.crear_evento, name='crear_evento'),
    path('<int:evento_id>/registrar/', views.registrar_usuario_evento, name='registrar_usuario_evento'),
    
    # READ
    path('', views.lista_eventos, name='lista_eventos'),
    path('<int:id>/', views.detalle_evento, name='detalle_evento'),
    path('mes/', views.eventos_mes, name='eventos_mes'),
    path('usuarios-activos/', views.usuarios_activos, name='usuarios_activos'),
    path('usuario/<int:usuario_id>/eventos/', views.eventos_usuario, name='eventos_usuario'),
    
    # UPDATE
    path('<int:id>/editar/', views.editar_evento, name='editar_evento'),
    path('registro/<int:registro_id>/editar/', views.editar_registro, name='editar_registro'),
    
    # DELETE
    path('<int:id>/eliminar/', views.eliminar_evento, name='eliminar_evento'),
    path('registro/<int:registro_id>/eliminar/', views.eliminar_registro, name='eliminar_registro'),
]
