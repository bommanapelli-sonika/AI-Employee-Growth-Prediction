from flask import Flask, render_template, request, jsonify
import pandas as pd
from semopy import Model, calc_stats
import os
import numpy as np

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    
    # Extract factors from 1-10 scale
    support = float(data.get('support', 5))
    efficacy = float(data.get('efficacy', 5))
    relevance = float(data.get('relevance', 5))
    
    # Manual prediction logic (Simplified Theoretical Model)
    intention_to_use = (0.4 * support) + (0.3 * efficacy) + (0.3 * relevance)
    growth_potential = (0.7 * intention_to_use) + np.random.normal(0, 0.1)
    
    return jsonify({
        "intention_score": round(intention_to_use, 2),
        "growth_score": round(growth_potential, 2),
        "status": "Success",
        "recommendation": "High" if growth_potential > 7 else "Moderate"
    })

@app.route('/upload-data', methods=['POST'])
def handle_upload():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
        
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    path = "temp_data.csv"
    try:
        # Save and Load Data
        file.save(path)
        data = pd.read_csv(path)

        # 1. Define Model Specification (Measurement + Structural)
        model_spec = """
            Support =~ q1 + q2 + q3
            Efficacy =~ q4 + q5 + q6
            Growth   =~ q7 + q8 + q9
            Growth ~ Support + Efficacy
        """
        
        # 2. Run SEM Analysis
        model = Model(model_spec)
        model.fit(data)
        estimates = model.inspect()
        
        # 3. Calculate Fit Indices for Model Validation
        stats = calc_stats(model)
        
        # Extract specific metrics safely
        def get_stat(name):
            try:
                return round(float(stats[name].iloc[0]), 3)
            except:
                return "N/A"

        fit_indices = {
            "CFI": get_stat('CFI'),
            "RMSEA": get_stat('RMSEA'),
            "SRMR": get_stat('SRMR'),
            "TLI": get_stat('TLI')
        }

        # 4. Generate Graphviz DOT String for Visualization
        dot_string = "digraph G { rankdir=LR; node [style=filled, color='#e1f5fe', fontname='Arial', shape=ellipse]; "

        for _, row in estimates.iterrows():
            # Only visualize the structural causal paths (~)
            if row['op'] == '~': 
                try:
                    p_val = float(row['p-value'])
                except (ValueError, TypeError):
                    p_val = 1.0 

                is_significant = p_val < 0.05
                color = "#2e7d32" if is_significant else "#9e9e9e"
                width = 2.5 if is_significant else 1.0
                
                est_val = round(float(row['Estimate']), 2)
                label = f"{est_val} (p={round(p_val, 3)})"
                
                dot_string += f'"{row["rval"]}" -> "{row["lval"]}" [label="{label}", color="{color}", penwidth={width}, fontname="Arial"]; '

        dot_string += "}" # Closing the DOT digraph

        return jsonify({
            "dot_string": dot_string,
            "fit_indices": fit_indices,
            "stats": estimates[estimates['op'] == '~'].to_dict(orient='records')
        })

    except Exception as e:
        return jsonify({"error": f"Statistical Error: {str(e)}"}), 500
    finally:
        if os.path.exists(path):
            os.remove(path)

if __name__ == '__main__':
    app.run(debug=True)