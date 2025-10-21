from flask import Flask, jsonify
from flask_cors import CORS
import pandas as pd

app = Flask(__name__)
CORS(app)

@app.route("/api/dados")
def get_dados():
    try:
        df = pd.read_parquet("data/gold/dados_gold.parquet")
        # Converte para JSON e salva para o frontend
        df.to_json("frontend/public/data/gold/dados_gold.json", orient="records", indent=2)
        return jsonify(df.to_dict(orient="records"))
    except FileNotFoundError:
        return jsonify({"error": "Dados não encontrados. Execute o pipeline primeiro."}), 404

if __name__ == "__main__":
    app.run(port=5000)
