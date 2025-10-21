# Project Structure

## Directory Organization

### Data Layers (Medallion Architecture)
- **data/raw/**: Source climate data (clima_2024_sample.csv)
- **data/bronze/**: Initial processed data in Parquet format
- **data/silver/**: Cleaned and validated data
- **data/gold/**: Analytics-ready data with insights and visualizations

### Processing Components
- **ingestion/**: Raw data ingestion scripts (ingest_climate.py)
- **transforms/**: Data transformation layers (bronze_to_silver.py, silver_to_gold.py)
- **analytics/**: Business logic and insights generation (insights.py)
- **pipelines/**: Orchestration and workflow management (run_all.py)

### Frontend Application
- **frontend/**: React-based dashboard application
  - **src/pages/**: Dashboard components (ClimateDashboard.jsx)
  - **public/data/**: Static data files for frontend consumption
  - Configuration files: package.json, vite.config.js, tailwind.config.js

### Infrastructure
- **.github/workflows/**: CI/CD pipeline configuration (ci.yml)
- **app.py**: Main Flask application entry point
- **requirements.txt**: Python dependencies
- **README.md**: Project documentation

## Core Components Relationships
1. **Data Flow**: raw → bronze → silver → gold
2. **Processing Chain**: ingestion → transforms → analytics
3. **Orchestration**: pipelines/run_all.py coordinates entire workflow
4. **Visualization**: Frontend consumes gold layer data
5. **Deployment**: CI/CD automates testing and deployment

## Architectural Patterns
- **Medallion Architecture**: Three-tier data processing (bronze/silver/gold)
- **ETL Pipeline**: Extract, Transform, Load pattern implementation
- **Microservices**: Separate components for ingestion, transformation, analytics
- **Frontend-Backend Separation**: React frontend with Python backend
- **Configuration-Driven**: Environment-specific settings and parameters