# Assistente Administrativo API

Base URL: `http://localhost:8000/`

Autenticação: JWT (Bearer). Obtenha o token via `POST /api/auth/jwt/create/` e envie `Authorization: Bearer <access>` nas requisições.

## Autenticação
- `POST /api/auth/jwt/create/` — Obter par de tokens (access/refresh)
  - body: `{ "username": "admin", "password": "***" }`
- `POST /api/auth/jwt/refresh/` — Renovar token de acesso
- `POST /api/auth/jwt/verify/` — Verificar token
- `GET /api/auth/me/` — Dados do usuário autenticado

## Usuários
- `GET /api/auth/users/` — Listar usuários (ADMIN, MANAGER, STAFF)
- `POST /api/auth/users/` — Criar usuário (ADMIN, MANAGER)
- `GET /api/auth/users/{id}/` — Detalhar usuário (ADMIN, MANAGER, STAFF)
- `PUT/PATCH /api/auth/users/{id}/` — Atualizar (ADMIN, MANAGER)
- `DELETE /api/auth/users/{id}/` — Remover (ADMIN)

Controle de Acesso (ACL) por grupos:
- ADMIN: total
- MANAGER: leitura + criação/edição
- STAFF: somente leitura

## Cadastros
Empresas
- `GET /api/cadastros/empresas/`
- `POST /api/cadastros/empresas/`
- `GET /api/cadastros/empresas/{id}/`
- `PUT/PATCH /api/cadastros/empresas/{id}/`
- `DELETE /api/cadastros/empresas/{id}/`

Clientes
- `GET /api/cadastros/clientes/`
- `POST /api/cadastros/clientes/`
- `GET /api/cadastros/clientes/{id}/`
- `PUT/PATCH /api/cadastros/clientes/{id}/`
- `DELETE /api/cadastros/clientes/{id}/`

Permissões: ADMIN (total), MANAGER (criar/editar/leitura), STAFF (leitura).

## Estoque
Produtos
- `GET /api/estoque/produtos/`
- `POST /api/estoque/produtos/`
- `GET /api/estoque/produtos/{id}/`
- `PUT/PATCH /api/estoque/produtos/{id}/`
- `DELETE /api/estoque/produtos/{id}/`

Permissões: ADMIN (total), MANAGER (criar/editar/leitura), STAFF (leitura).

## Documentação interativa
- OpenAPI JSON: `GET /api/schema/`
- Swagger UI: `GET /api/docs/`
- Redoc: `GET /api/redoc/`

## Execução local
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Em seguida, autentique em `/api/auth/jwt/create/` e acesse os endpoints com o header `Authorization: Bearer <token>`.

