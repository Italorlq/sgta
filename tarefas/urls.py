from django.urls import path
from . import views

urlpatterns = [
    path('tarefas/',         views.listar_tarefas,  name='listar-tarefas'),
    path('tarefas/abertas/', views.tarefas_abertas, name='tarefas-abertas'),
]
