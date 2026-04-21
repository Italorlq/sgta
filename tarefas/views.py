from django.http import JsonResponse
from .models import Tarefa


def listar_tarefas(request):
    """
    GET /api/tarefas/
    Retorna todas as tarefas, incluindo o nome do usuário responsável.
    """
    tarefas = Tarefa.objects.all()

    dados = []
    for t in tarefas:
        dados.append({
            'id':                  t.id,
            'titulo':              t.titulo,
            'descricao':           t.descricao,
            'status':              t.get_status_display(),
            'data_criacao':        t.data_criacao.strftime('%d/%m/%Y %H:%M'),
            # Exibe o nome do responsável, ou null se não houver
            'usuario_responsavel': t.usuario_responsavel.nome if t.usuario_responsavel else None,
        })

    return JsonResponse(dados, safe=False)


def tarefas_abertas(request):
    """
    GET /api/tarefas/abertas/
    Retorna apenas tarefas com status 'aberta'.
    """
    tarefas = Tarefa.objects.filter(status=Tarefa.STATUS_ABERTA)

    dados = []
    for t in tarefas:
        dados.append({
            'id':                  t.id,
            'titulo':              t.titulo,
            'descricao':           t.descricao,
            'status':              t.get_status_display(),
            'data_criacao':        t.data_criacao.strftime('%d/%m/%Y %H:%M'),
            'usuario_responsavel': t.usuario_responsavel.nome if t.usuario_responsavel else None,
        })

    return JsonResponse(dados, safe=False)
