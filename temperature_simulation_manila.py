import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# relative paths where to read/write the files
CSV_PATH = 'manila_jan_2026_data.csv'
HOURLY_CSV_OUTPUT = 'manila_simulated_hourly.csv'
PLOT_OUTPUT = 'manila_temperature_plots.png'

def generate_manila_data(csv_path=CSV_PATH):
    # load daily high/low data
    daily_data = pd.read_csv(csv_path)
    
    hourly_records = []
    
    for _, row in daily_data.iterrows():
        day = int(row['Day'])
        high = row['High']
        low = row['Low']
        
        # Diurnal profile: Coldest at 5 AM, Warmest at 2 PM
        for hour in range(24):
            # sinusoidal interpolation
            temp_base = low + (high - low) * (1 - np.cos(2 * np.pi * (hour - 5) / 24)) / 2
            noise = np.random.normal(0, 0.5)
            temp = temp_base + noise
            
            hourly_records.append({
                'Day': day,
                'Hour': hour,
                'Temperature': temp
            })
            
    return pd.DataFrame(hourly_records)

def visualize_manila(df):
    plt.figure(figsize=(15, 7))
    
    # Plot 1: Full Month Trend (Hourly)
    plt.subplot(2, 1, 1)
    sns.lineplot(data=df, x=df.index, y='Temperature', color='teal')
    plt.title('Manila Hourly Temperature - January 2026 (Simulated)')
    plt.xlabel('Hour Index (Jan 1 - Jan 31)')
    plt.ylabel('Temperature (°C)')
    plt.grid(True, alpha=0.3)
    
    # Plot 2: Daily Averages and Range
    plt.subplot(2, 1, 2)
    daily_stats = df.groupby('Day')['Temperature'].agg(['min', 'max', 'mean']).reset_index()
    plt.fill_between(daily_stats['Day'], daily_stats['min'], daily_stats['max'], color='orange', alpha=0.2, label='Daily Range')
    plt.plot(daily_stats['Day'], daily_stats['mean'], marker='o', color='red', label='Daily Mean')
    plt.title('Daily Temperature Range and Mean in Manila')
    plt.xlabel('Day of January')
    plt.ylabel('Temperature (°C)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(PLOT_OUTPUT)
    print(f"Manila visualization saved as '{PLOT_OUTPUT}'")

if __name__ == "__main__":
    # Check if CSV exists
    if not os.path.exists(CSV_PATH):
        raise FileNotFoundError(f"CSV not found: {CSV_PATH}. Please put the CSV in the same folder as this script.")
    
    df_manila = generate_manila_data()
    df_manila.to_csv(HOURLY_CSV_OUTPUT, index=False)
    print(f"Hourly data saved as '{HOURLY_CSV_OUTPUT}'")
    
    visualize_manila(df_manila)
    
    print("\nManila January 2026 Statistics:")
    print(df_manila['Temperature'].describe())
