from django.http import JsonResponse
from .models import Usuario


def listar_usuarios(request):
    """
    GET /api/usuarios/
    Retorna todos os usuários cadastrados.
    """
    usuarios = Usuario.objects.all()

    dados = []
    for u in usuarios:
        dados.append({
            'id':           u.id,
            'nome':         u.nome,
            'email':        u.email,
            'ativo':        u.ativo,
            'data_criacao': u.data_criacao.strftime('%d/%m/%Y %H:%M'),
        })

    return JsonResponse(dados, safe=False)


def buscar_usuario_por_id(request, id):
    """
    GET /api/usuarios/<id>/
    Retorna um usuário específico ou erro 404.
    """
    try:
        u = Usuario.objects.get(pk=id)
    except Usuario.DoesNotExist:
        return JsonResponse({'erro': 'Usuário não encontrado.'}, status=404)

    return JsonResponse({
        'id':           u.id,
        'nome':         u.nome,
        'email':        u.email,
        'ativo':        u.ativo,
        'data_criacao': u.data_criacao.strftime('%d/%m/%Y %H:%M'),
    })
