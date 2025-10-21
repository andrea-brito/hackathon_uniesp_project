# Technology Stack

## Programming Languages
- **Python 3.x**: Backend data processing, analytics, and Flask application
- **JavaScript/JSX**: Frontend React application
- **CSS**: Styling with Tailwind CSS framework

## Backend Dependencies
- **pandas (>=1.3)**: Data manipulation and analysis
- **pyarrow**: Parquet file format support
- **matplotlib**: Data visualization and chart generation
- **Flask**: Web application framework (implied by app.py)

## Frontend Dependencies
- **React (^18.2.0)**: UI framework
- **React DOM (^18.2.0)**: React rendering
- **Recharts (^2.12.0)**: Chart and visualization library
- **Tailwind CSS (^3.3.2)**: Utility-first CSS framework
- **Vite (^4.4.9)**: Build tool and development server

## Build Systems
- **Vite**: Frontend build tool with hot reload
- **PostCSS**: CSS processing with Autoprefixer
- **Python venv**: Virtual environment management

## Development Commands

### Backend Setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Run Complete Pipeline
```bash
python pipelines/run_all.py
```

### Frontend Development
```bash
cd frontend
npm install
npm run dev      # Development server
npm run build    # Production build
npm run preview  # Preview build
```

## File Formats
- **CSV**: Raw climate data input
- **Parquet**: Processed data storage (bronze/silver/gold layers)
- **JSON**: Frontend data consumption
- **PNG**: Generated visualization outputs

## CI/CD
- **GitHub Actions**: Automated workflow in .github/workflows/ci.yml
- **Python Testing**: Automated script execution and validation