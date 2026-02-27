# Performance Analysis of Induction Motors Under Partial Load

This repository contains a technical analysis of the performance of induction motors under partial load conditions. It explores the impact of varying load on efficiency, power factor, and energy consumption, comparing different efficiency classes (IE2, IE3, IE4).

## Project Structure

```
performance-analysis-induction-motor-partial-load/
│
├── README.md
├── LICENSE
├── requirements.txt
│
├── data/
│   └── motor_parameters.csv
│
├── notebooks/
│   └── simulation_partial_load.ipynb
│
├── src/
│   └── motor_model.py
│
├── images/
│   ├── efficiency_vs_load.png
│   ├── power_factor_vs_load.png
│   └── losses_vs_load.png
│
└── paper/
    └── Performance_Analysis_Induction_Motor_Partial_Load.pdf
```

## Contents

*   `README.md`: This file, providing an overview of the project.
*   `LICENSE`: The license under which this project is distributed.
*   `requirements.txt`: Python dependencies required to run the simulations.
*   `data/`: Contains `motor_parameters.csv`, the simulated data for motor performance.
*   `notebooks/`: Includes `simulation_partial_load.ipynb`, a Jupyter notebook detailing the simulation process and analysis.
*   `src/`: Contains `motor_model.py`, the Python script for the induction motor simulation model.
*   `images/`: Stores generated plots, including efficiency, power factor, and loss distribution curves.
*   `paper/`: Contains `Performance_Analysis_Induction_Motor_Partial_Load.pdf`, the full technical report in PDF format.

## Getting Started

To run the simulations and reproduce the results, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/performance-analysis-induction-motor-partial-load.git
    cd performance-analysis-induction-motor-partial-load
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the simulation:**
    ```bash
    python src/generate_results.py
    ```
    This will generate the `motor_parameters.csv` file in the `data/` directory and the plots in the `images/` directory.

4.  **View the notebook:**
    Open `notebooks/simulation_partial_load.ipynb` in a Jupyter environment to explore the analysis interactively.

## Key Findings

*   **Efficiency Drop at Partial Loads**: Motors, especially lower efficiency classes, experience a significant drop in efficiency when operating below 40-50% of their nominal load.
*   **Power Factor Degradation**: The power factor also deteriorates considerably at partial loads, leading to higher reactive power consumption.
*   **IE4 Advantage**: High-efficiency motors (IE4) maintain better efficiency across a wider range of loads, offering substantial energy savings and reduced operational costs in applications with frequent partial load operation.

## Contributing

Feel free to fork the repository, open issues, or submit pull requests. Any contributions are welcome!
