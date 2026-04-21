from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = [
        ('usuarios', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Tarefa',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('titulo',      models.CharField(max_length=200, verbose_name='Título')),
                ('descricao',   models.TextField(blank=True, verbose_name='Descrição')),
                ('status',      models.CharField(
                    choices=[('aberta','Aberta'),('em_andamento','Em Andamento'),('concluida','Concluída')],
                    default='aberta', max_length=20, verbose_name='Status'
                )),
                ('data_criacao', models.DateTimeField(auto_now_add=True, verbose_name='Data de Criação')),
                ('usuario_responsavel', models.ForeignKey(
                    blank=True, null=True,
                    on_delete=django.db.models.deletion.SET_NULL,
                    to='usuarios.usuario',
                    verbose_name='Usuário Responsável'
                )),
            ],
            options={'verbose_name': 'Tarefa', 'verbose_name_plural': 'Tarefas', 'ordering': ['-data_criacao']},
        ),
    ]
