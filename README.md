# adm_backend

Backend Django REST para o projeto Assistente Administrativo, com autenticação JWT, ACL por grupos (ADMIN, MANAGER, STAFF), CORS e documentação OpenAPI.

## Requisitos
- Python 3.9+
- Pip

## Instalação
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Principais endpoints
- Auth JWT: `POST /api/auth/jwt/create/`, `POST /api/auth/jwt/refresh/`, `POST /api/auth/jwt/verify/`
- Usuário atual: `GET /api/auth/me/`
- Usuários: `GET/POST /api/auth/users/`, `GET/PUT/PATCH/DELETE /api/auth/users/{id}/`
- Cadastros: Empresas e Clientes em `/api/cadastros/...`
- Estoque: Produtos em `/api/estoque/...`
- Docs: Swagger `/api/docs/`, Redoc `/api/redoc/`, Schema `/api/schema/`

Detalhes em `API.md`.

## ACL (Grupos)
- ADMIN: total
- MANAGER: leitura + criar/editar
- STAFF: somente leitura

Os grupos são criados/atualizados automaticamente após `migrate`.
