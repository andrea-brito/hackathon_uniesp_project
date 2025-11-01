# Climate Data Analytics Platform - Hackathon Uniesp

## 📋 Visão Geral

Plataforma completa de processamento e análise de dados climáticos para cidades brasileiras, desenvolvida para o Hackathon Uniesp. O sistema implementa uma pipeline de dados completa desde a ingestão de dados brutos até visualizações interativas em dashboard.

### 🎯 Funcionalidades Principais

- **Pipeline de Dados Multi-camada**: Processa dados climáticos através das camadas bronze, silver e gold (arquitetura medallion)
- **Analytics Climáticos**: Análise automatizada de padrões de temperatura e precipitação
- **Dashboard Interativo**: Frontend React com gráficos e visualizações usando Recharts
- **Insights Automatizados**: Gera insights específicos como dias mais quentes/chuvosos para cidades alvo
- **CI/CD**: Workflow GitHub Actions para testes e deploy automatizados

## 🏗️ Arquitetura

### Estrutura de Diretórios

```
hackathon_uniesp_project/
├── data/                          # Camadas de dados (Medallion Architecture)
│   ├── raw/                       # Dados brutos (clima_2024_sample.csv)
│   ├── bronze/                    # Dados processados inicialmente
│   ├── silver/                    # Dados limpos e validados
│   └── gold/                      # Dados prontos para analytics
├── ingestion/                     # Scripts de ingestão
│   └── ingest_climate.py
├── transforms/                    # Transformações de dados
│   ├── bronze_to_silver.py
│   └── silver_to_gold.py
├── analytics/                     # Lógica de negócio e insights
│   └── insights.py
├── pipelines/                     # Orquestração de workflows
│   └── run_all.py
├── frontend/                      # Aplicação React
│   ├── src/pages/
│   │   └── ClimateDashboard.jsx
│   ├── public/data/
│   └── package.json
├── .github/workflows/             # CI/CD
│   └── ci.yml
├── app.py                         # Aplicação Flask principal
└── requirements.txt               # Dependências Python
```

### Fluxo de Dados

```
Raw Data → Bronze → Silver → Gold → Dashboard
    ↓         ↓        ↓       ↓        ↓
  CSV    → Parquet → Clean → Analytics → React
```

## 🚀 Configuração e Instalação

### Pré-requisitos

- Python 3.8+
- Node.js 16+
- Git

### 1. Backend Setup

```bash
# Clone o repositório
git clone <repository-url>
cd hackathon_uniesp_project

# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente virtual
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

### 2. Frontend Setup

```bash
cd frontend
npm install
```

## 🔧 Como Usar

### Executar Pipeline Completo

```bash
# Executa toda a pipeline de dados (ingestion → transforms → analytics)
python pipelines/run_all.py
```

### Iniciar Aplicação

#### Backend (Flask API)
```bash
python app.py
# API disponível em: http://localhost:5000
```

#### Frontend (React Dashboard)
```bash
cd frontend
npm run dev
# Dashboard disponível em: http://localhost:5173
```

### Comandos de Desenvolvimento

```bash
# Frontend
npm run build    # Build de produção
npm run preview  # Preview do build

# Pipeline individual
python ingestion/ingest_climate.py      # Apenas ingestão
python transforms/bronze_to_silver.py   # Bronze → Silver
python transforms/silver_to_gold.py     # Silver → Gold
python analytics/insights.py            # Gerar insights
```

## 🛠️ Stack Tecnológico

### Backend
- **Python 3.x**: Processamento de dados e API
- **pandas**: Manipulação de dados
- **pyarrow**: Suporte a formato Parquet
- **matplotlib**: Visualizações
- **Flask**: Framework web
- **flask-cors**: CORS para API

### Frontend
- **React 18.2**: Framework UI
- **Recharts 2.12**: Biblioteca de gráficos
- **Tailwind CSS 3.3**: Framework CSS
- **Vite 4.4**: Build tool

### Ferramentas
- **GitHub Actions**: CI/CD
- **Parquet**: Formato de dados otimizado
- **JSON**: Comunicação frontend-backend

## 📊 Endpoints da API

### GET /api/dados
Retorna dados processados da camada gold

**Resposta de Sucesso:**
```json
[
  {
    "cidade": "João Pessoa",
    "data": "2024-01-01",
    "temp_max": 32.5,
    "temp_min": 24.1,
    "precipitacao": 0.0
  }
]
```

**Resposta de Erro:**
```json
{
  "error": "Dados não encontrados. Execute o pipeline primeiro."
}
```

## 📈 Insights Implementados

O sistema gera automaticamente:

- **Dia mais quente de 2024** em João Pessoa
- **Dia mais chuvoso de 2024** em Patos
- **Médias de temperatura** por estado
- **Padrões de precipitação** mensais
- **Visualizações** salvas em PNG

## 🔄 CI/CD

O projeto inclui workflow GitHub Actions (`.github/workflows/ci.yml`) que:

1. Configura ambiente Python
2. Instala dependências
3. Executa pipeline completa
4. Valida geração de dados

## 📁 Formatos de Dados

- **Entrada**: CSV (dados climáticos brutos)
- **Processamento**: Parquet (bronze/silver/gold)
- **API**: JSON (comunicação frontend)
- **Visualizações**: PNG (gráficos salvos)

## 🎯 Casos de Uso

- Análise de tendências climáticas para cidades brasileiras
- Identificação de padrões históricos de clima
- Template para projetos similares de dados
- Recurso educacional para conceitos de engenharia de dados
- Submissão para competições de dados climáticos

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto foi desenvolvido para o Hackathon Uniesp.

## 🆘 Troubleshooting

### Problemas Comuns

**Erro: "Dados não encontrados"**
- Execute `python pipelines/run_all.py` primeiro

**Frontend não carrega dados**
- Verifique se o backend está rodando na porta 5000
- Confirme que o arquivo `frontend/public/data/gold/dados_gold.json` existe

**Erro de dependências**
- Verifique se o ambiente virtual está ativado
- Execute `pip install -r requirements.txt` novamente

---

**Desenvolvido para Hackathon Uniesp** 🏆