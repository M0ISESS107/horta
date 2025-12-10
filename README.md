# HortaColetiva - Backend (Django)

Projeto backend em Django com os modelos do seu **Modelo Lógico**.

## O que tem aqui
- Projeto Django `hortacoletiva_project`
- App `horta` com models: Usuario (custom), Canteiro, Mutirao, PresencaMutirao, Producao, Relatorio
- APIs REST com Django REST Framework
- `requirements.txt`

## Passo-a-passo para rodar (Linux / macOS / WSL / Git Bash)
1. Clonar / baixar e descompactar o zip.
2. Entrar na pasta do projeto:
   ```
   cd hortacoletiva_backend
   ```
3. Criar e ativar um virtualenv:
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```
   (no Windows PowerShell: `.\.venv\Scripts\Activate.ps1`)
4. Instalar dependências:
   ```
   pip install -r requirements.txt
   ```
5. Fazer as migrations:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```
6. Criar um superusuário:
   ```
   python manage.py createsuperuser
   ```
7. Rodar o servidor:
   ```
   python manage.py runserver
   ```
8. Acesse a API em `http://127.0.0.1:8000/api/` e o admin em `http://127.0.0.1:8000/admin/`.

## Observações
- O projeto usa um **Custom User** (AUTH_USER_MODEL) para refletir o campo `tipo` (coordenador/voluntario).
- Banco padrão: SQLite (arquivo `db.sqlite3`).
- Se quiser dockerizar, me avise que adiciono Dockerfile e docker-compose.
