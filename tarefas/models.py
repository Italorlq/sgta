from django.db import models
from usuarios.models import Usuario


class Tarefa(models.Model):

    STATUS_ABERTA       = 'aberta'
    STATUS_EM_ANDAMENTO = 'em_andamento'
    STATUS_CONCLUIDA    = 'concluida'

    STATUS = [
        (STATUS_ABERTA,       'Aberta'),
        (STATUS_EM_ANDAMENTO, 'Em Andamento'),
        (STATUS_CONCLUIDA,    'Concluída'),
    ]

    titulo      = models.CharField(max_length=200, verbose_name='Título')
    descricao   = models.TextField(blank=True, verbose_name='Descrição')
    status      = models.CharField(
                    max_length=20,
                    choices=STATUS,
                    default=STATUS_ABERTA,
                    verbose_name='Status'
                  )
    data_criacao = models.DateTimeField(auto_now_add=True, verbose_name='Data de Criação')

    # ForeignKey para Usuario: null=True + SET_NULL garante que
    # ao deletar o usuário, a tarefa NÃO é excluída
    usuario_responsavel = models.ForeignKey(
        Usuario,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        verbose_name='Usuário Responsável',
    )

    class Meta:
        verbose_name        = 'Tarefa'
        verbose_name_plural = 'Tarefas'
        ordering            = ['-data_criacao']

    def __str__(self):
        return self.titulo
