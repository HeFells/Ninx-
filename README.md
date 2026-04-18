# Ninx Hub (Hugging Face-like Platform)

Plataforma completa com backend FastAPI, frontend Next.js, workers de inferência com Celery/Redis, armazenamento S3-compatible e banco PostgreSQL.

## Estrutura de pastas

```text
backend/        # API e domínio
frontend/       # Aplicação web
ml/             # Pipeline de ML e registry
database/       # Schema e migrações
storage/        # Convenções de armazenamento de artefatos
docker/         # Infra docker adicional
scripts/        # Scripts de bootstrap/deploy
tests/          # Testes de ponta a ponta
```

## Arquitetura

- **backend/**: API REST com arquitetura limpa (controllers, services, repositories, schemas).
- **frontend/**: Next.js App Router com Home, Model Hub, Datasets, Spaces e Auth.
- **ml/**: diretórios de inferência, treinamento e registro de modelos.
- **database/**: schema SQL para usuários, artefatos e jobs de inferência.
- **docker-compose.yml**: stack completa para desenvolvimento e staging.

## Módulos principais

1. **Auth**: JWT, hash de senha com bcrypt, cadastro/login.
2. **Users**: perfil, metadados e governança de conta.
3. **Models**: catálogo de modelos e storage key de checkpoints.
4. **Datasets**: catálogo de datasets e versionamento básico.
5. **Inference**: endpoint `/inference/completions` com enfileiramento Celery.
6. **Upload**: URL assinada para upload direto em object storage.

## Execução local

```bash
./scripts/bootstrap.sh
```

Serviços:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000/docs
- MinIO Console: http://localhost:9001
