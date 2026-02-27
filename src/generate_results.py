import sys
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from motor_model import InductionMotor

# Add src to path if needed
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def run_analysis():
    # Define motors to compare
    motors = [
        InductionMotor("Standard Motor (IE2)", 30, 400, 4, 'IE2'),
        InductionMotor("High Efficiency (IE3)", 30, 400, 4, 'IE3'),
        InductionMotor("Super Premium (IE4)", 30, 400, 4, 'IE4')
    ]
    
    loads = np.linspace(0.1, 1.0, 20)
    all_data = []
    
    # Directory for images
    img_dir = '../images'
    if not os.path.exists(img_dir):
        os.makedirs(img_dir)

    # 1. Efficiency vs Load
    plt.figure(figsize=(10, 6))
    for m in motors:
        results = m.simulate(loads)
        df = pd.DataFrame(results)
        df['motor'] = m.name
        all_data.append(df)
        plt.plot(df['load'] * 100, df['efficiency'] * 100, label=m.name, linewidth=2)
    
    plt.title('Efficiency vs Load Fraction', fontsize=14)
    plt.xlabel('Load (%)', fontsize=12)
    plt.ylabel('Efficiency (%)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.savefig(os.path.join(img_dir, 'efficiency_vs_load.png'), dpi=300)
    plt.close()

    # 2. Power Factor vs Load
    plt.figure(figsize=(10, 6))
    for m in motors:
        results = m.simulate(loads)
        df = pd.DataFrame(results)
        plt.plot(df['load'] * 100, df['power_factor'], label=m.name, linewidth=2)
    
    plt.title('Power Factor vs Load Fraction', fontsize=14)
    plt.xlabel('Load (%)', fontsize=12)
    plt.ylabel('Power Factor', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.savefig(os.path.join(img_dir, 'power_factor_vs_load.png'), dpi=300)
    plt.close()

    # 3. Losses vs Load (Using IE3 as baseline)
    plt.figure(figsize=(10, 6))
    m_ie3 = motors[1]
    results = m_ie3.simulate(loads)
    df = pd.DataFrame(results)
    
    # Approximate split of losses
    p_fixed = m_ie3.p_fixed / 1000
    p_var_nom = m_ie3.p_var_nom / 1000
    
    plt.fill_between(df['load'] * 100, 0, p_fixed, label='Fixed Losses (Iron/Mech)', alpha=0.3)
    plt.fill_between(df['load'] * 100, p_fixed, p_fixed + (p_var_nom * df['load']**2), label='Variable Losses (Copper)', alpha=0.3)
    
    plt.title(f'Loss Distribution - {m_ie3.name}', fontsize=14)
    plt.xlabel('Load (%)', fontsize=12)
    plt.ylabel('Losses (kW)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.savefig(os.path.join(img_dir, 'losses_vs_load.png'), dpi=300)
    plt.close()

    # Save data to CSV
    final_df = pd.concat(all_data)
    data_dir = '../data'
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
    final_df.to_csv(os.path.join(data_dir, 'motor_parameters.csv'), index=False)
    
    print("Analysis complete. Data and images generated.")

if __name__ == "__main__":
    run_analysis()
