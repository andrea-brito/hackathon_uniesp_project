# Hackathon Uniesp - Projeto Base (Gerado automaticamente)

## Estrutura
[
  "data/raw",
  "data/bronze",
  "data/silver",
  "data/gold",
  "ingestion",
  "transforms",
  "analytics",
  "pipelines",
  ".github/workflows"
]

## Como usar (local)
1. Criar um virtualenv e instalar dependências:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # ou .venv\Scripts\activate no Windows
   pip install -r requirements.txt
   ```
2. Rodar pipeline completo:
   ```bash
   python pipelines/run_all.py
   ```

Os dados de exemplo estão em `data/raw/clima_2024_sample.csv`. O pipeline grava camadas em `data/bronze`, `data/silver` e `data/gold`.

## Perguntas obrigatórias (implementadas nos scripts de analytics)
- Dia mais quente de 2024 em João Pessoa (exemplo).
- Dia mais chuvoso de 2024 em Patos (exemplo).

## CI/CD
Há um workflow de exemplo em `.github/workflows/ci.yml` que roda os scripts (Python).

