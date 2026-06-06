import pandas as pd
import numpy as np

def save_and_log(df, filename):
    df.round().clip(1, 5).astype(int).to_csv(filename, index=False)
    print(f"Created: {filename}")

def generate_varied_fits(n_samples=400):
    np.random.seed(42)
    
    # Base Latent Variables
    s_lat = np.random.normal(3, 0.6, n_samples)
    e_lat = np.random.normal(3, 0.6, n_samples)
    r_lat = np.random.normal(3, 0.6, n_samples)

    # --- 1. EXCELLENT FIT ---
    # Logic: Indicators are highly correlated with latents (error=0.05) 
    # and the structural path is very clean.
    g_lat_perfect = (0.5 * s_lat) + (0.4 * e_lat) + (0.3 * r_lat) + np.random.normal(0, 0.1, n_samples)
    
    excellent_df = pd.DataFrame({
        'q1': s_lat + np.random.normal(0, 0.05, n_samples), 'q2': s_lat + np.random.normal(0, 0.05, n_samples), 'q3': s_lat + np.random.normal(0, 0.05, n_samples),
        'q4': e_lat + np.random.normal(0, 0.05, n_samples), 'q5': e_lat + np.random.normal(0, 0.05, n_samples), 'q6': e_lat + np.random.normal(0, 0.05, n_samples),
        'q7': g_lat_perfect + np.random.normal(0, 0.05, n_samples), 'q8': g_lat_perfect + np.random.normal(0, 0.05, n_samples), 'q9': g_lat_perfect + np.random.normal(0, 0.05, n_samples),
        'q10': r_lat + np.random.normal(0, 0.05, n_samples), 'q11': r_lat + np.random.normal(0, 0.05, n_samples), 'q12': r_lat + np.random.normal(0, 0.05, n_samples)
    })
    save_and_log(excellent_df, 'fit_excellent.csv')

    # --- 2. POOR FIT (High Noise) ---
    # Logic: Indicators have high measurement error (error=0.8). 
    # The SEM will struggle to "group" q1-q3 together.
    poor_df = pd.DataFrame({
        'q1': s_lat + np.random.normal(0, 0.8, n_samples), 'q2': s_lat + np.random.normal(0, 0.8, n_samples), 'q3': s_lat + np.random.normal(0, 0.8, n_samples),
        'q4': e_lat + np.random.normal(0, 0.8, n_samples), 'q5': e_lat + np.random.normal(0, 0.8, n_samples), 'q6': e_lat + np.random.normal(0, 0.8, n_samples),
        'q7': g_lat_perfect + np.random.normal(0, 0.8, n_samples), 'q8': g_lat_perfect + np.random.normal(0, 0.8, n_samples), 'q9': g_lat_perfect + np.random.normal(0, 0.8, n_samples),
        'q10': r_lat + np.random.normal(0, 0.8, n_samples), 'q11': r_lat + np.random.normal(0, 0.8, n_samples), 'q12': r_lat + np.random.normal(0, 0.8, n_samples)
    })
    save_and_log(poor_df, 'fit_poor.csv')

    # --- 3. GARBAGE FIT (Random) ---
    # Logic: All questions are independent random noise. 
    # There is NO underlying structure for semopy to find.
    garbage_df = pd.DataFrame(
        np.random.uniform(1, 5, size=(n_samples, 12)),
        columns=[f'q{i}' for i in range(1, 13)]
    )
    save_and_log(garbage_df, 'fit_garbage.csv')

if __name__ == "__main__":
    generate_varied_fits()