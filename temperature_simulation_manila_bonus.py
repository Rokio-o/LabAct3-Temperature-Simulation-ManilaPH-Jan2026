import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


# File paths 
CSV_PATH = 'manila_jan_2026_data.csv'
BONUS_CSV_OUTPUT = 'manila_simulated_bonus.csv'
BONUS_PLOT_OUTPUT = 'manila_bonus_plot.png'


# Generate hourly bonus data
def generate_manila_bonus(csv_path=CSV_PATH):
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"CSV not found: {csv_path}. Place it in the same folder as this script.")

    daily_data = pd.read_csv(csv_path)
    hourly_records = []

    for _, row in daily_data.iterrows():
        day = int(row['Day'])
        high = row['High']
        low = row['Low']

        # Humidity + Temperature simulation
        for hour in range(24):
            # Base Temperature (sinusoidal)
            temp_base = low + (high - low) * (1 - np.cos(2 * np.pi * (hour - 5) / 24)) / 2
            noise = np.random.normal(0, 0.4)
            temp = temp_base + noise

            # Humidity: higher at night, lower during day
            humidity_base = 85 - 25 * (1 - np.cos(2 * np.pi * (hour - 5) / 24)) / 2
            humidity = humidity_base + np.random.normal(0, 2)

            # Feel-Like Temperature (Heat Index simplified)
            heat_index_impact = (humidity / 100) * (temp_base - 20) if temp_base > 25 else 0
            feel_like = temp + heat_index_impact

            hourly_records.append({
                'Day': day,
                'Hour': hour,
                'Temperature': temp,
                'Humidity': humidity,
                'Feel_Like': feel_like
            })

    return pd.DataFrame(hourly_records)

# Visualize the bonus data
def visualize_manila_bonus(df):
    # Plot first 3 days
    subset = df[df['Day'] <= 3].copy()
    subset['Time'] = subset.index

    fig, ax1 = plt.subplots(figsize=(12, 6))

    # Temperature and Feel-Like
    ax1.set_xlabel('Hour Index (Jan 1 - Jan 3)')
    ax1.set_ylabel('Temperature (°C)', color='red')
    ax1.plot(subset['Time'], subset['Temperature'], color='red', label='Actual Temp')
    ax1.plot(subset['Time'], subset['Feel_Like'], color='darkred', linestyle='--', label='Heat Index (Feel Like)')
    ax1.tick_params(axis='y', labelcolor='red')
    ax1.legend(loc='upper left')

    # Humidity on second y-axis
    ax2 = ax1.twinx()
    ax2.set_ylabel('Humidity (%)', color='blue')
    ax2.plot(subset['Time'], subset['Humidity'], color='blue', alpha=0.3, label='Humidity')
    ax2.fill_between(subset['Time'], 60, subset['Humidity'], color='blue', alpha=0.1)
    ax2.tick_params(axis='y', labelcolor='blue')

    plt.title('Manila: Temperature, Humidity, and Heat Index (Jan 1-3, 2026)')
    fig.tight_layout()

    # Save and show
    plt.savefig(BONUS_PLOT_OUTPUT)
    plt.show()
    print(f"Manila bonus visualization saved as '{BONUS_PLOT_OUTPUT}'")

# Main Execution
if __name__ == "__main__":
    df_bonus = generate_manila_bonus()
    df_bonus.to_csv(BONUS_CSV_OUTPUT, index=False)
    print(f"Hourly bonus data saved as '{BONUS_CSV_OUTPUT}'")
    visualize_manila_bonus(df_bonus)
