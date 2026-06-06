import pandas as pd
from semopy import Model, calc_stats

def run_sem_analysis(csv_path):
    data = pd.read_csv(csv_path)

    # SEM Model Specification
    model_spec = """
        # Measurement Model
        Support =~ q1 + q2 + q3
        Efficacy =~ q4 + q5 + q6
        Growth   =~ q7 + q8 + q9
        
        # Structural Paths
        Growth ~ Support + Efficacy
    """

    model = Model(model_spec)
    model.fit(data)
    
    # 1. Get Path Coefficients & P-Values
    estimates = model.inspect()
    
    # 2. Get Goodness of Fit indices (CFI, TLI, RMSEA)
    stats = calc_stats(model)
    
    return estimates, stats

# Test Run
if __name__ == "__main__":
    est, stats = run_sem_analysis('employee_data.csv')
    print("\n--- Structural Paths ---")
    print(est[est['op'] == '~'][['lval', 'rval', 'Estimate', 'p-value']])
    print("\n--- Model Fit Indices ---")
    print(stats.T)
def get_graphviz_data(estimates):
    """
    Converts semopy estimates into a DOT string for Graphviz.
    """
    dot = "digraph G {\n"
    dot += '  rankdir=LR; node [shape=ellipse, style=filled, color=lightblue];\n'
    
    # Filter for structural paths (~) and measurement models (=~)
    for _, row in estimates.iterrows():
        l, r, coeff, p = row['lval'], row['rval'], row['Estimate'], row['p-value']
        
        # Only show significant paths or main structural paths
        if row['op'] == '~':
            color = "black" if p < 0.05 else "gray"
            style = "bold" if p < 0.05 else "dashed"
            dot += f'  "{r}" -> "{l}" [label="{round(coeff, 2)}", color={color}, style={style}];\n'
            
    dot += "}"
    return dot