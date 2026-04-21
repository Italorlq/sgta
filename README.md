# 📋 SGTA — Sistema de Gerenciamento de Tarefas Acadêmicas

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![Django](https://img.shields.io/badge/Django-4.2-green?style=flat-square&logo=django)
![DRF](https://img.shields.io/badge/DRF-3.15-red?style=flat-square)

> API REST para gerenciamento de tarefas com usuários responsáveis.

## 🔗 Endpoints

| Método | URL | Descrição |
|---|---|---|
| GET | `/api/tarefas/` | Lista todas as tarefas |
| GET | `/api/tarefas/abertas/` | Lista tarefas abertas |
| GET | `/api/usuarios/` | Lista todos os usuários |
| GET | `/api/usuarios/<id>/` | Busca usuário por ID |

## 🚀 Como rodar

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
