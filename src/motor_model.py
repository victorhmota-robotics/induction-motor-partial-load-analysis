import numpy as np

class InductionMotor:
    """
    Simulates an induction motor performance under various load conditions.
    """
    def __init__(self, name, power_kw, voltage_v, poles, efficiency_class='IE3'):
        self.name = name
        self.p_nominal = power_kw * 1000  # Watts
        self.v_nominal = voltage_v
        self.poles = poles
        self.efficiency_class = efficiency_class
        self.f_nominal = 60  # Hz
        self.ns = (120 * self.f_nominal) / self.poles
        
        # Approximate parameters based on efficiency class and power
        # These are representative values for the simulation
        if efficiency_class == 'IE2':
            self.eta_nominal = 0.91
        elif efficiency_class == 'IE3':
            self.eta_nominal = 0.93
        elif efficiency_class == 'IE4':
            self.eta_nominal = 0.95
        else:
            self.eta_nominal = 0.90

        # Fixed losses (Iron, friction, windage) - approx 30% of total losses at nominal
        total_losses_nom = self.p_nominal * (1 - self.eta_nominal) / self.eta_nominal
        self.p_fixed = total_losses_nom * 0.35
        
        # Variable losses at nominal (Copper losses)
        self.p_var_nom = total_losses_nom - self.p_fixed
        
        # Nominal current approximation
        self.pf_nominal = 0.85
        self.i_nominal = self.p_nominal / (np.sqrt(3) * self.v_nominal * self.eta_nominal * self.pf_nominal)

    def simulate(self, load_fractions):
        """
        Calculates performance metrics for a list of load fractions (0.0 to 1.0).
        """
        results = []
        for load in load_fractions:
            p_out = self.p_nominal * load
            
            # Variable losses are proportional to square of current (approx square of load)
            p_var = self.p_var_nom * (load**2)
            
            p_total_losses = self.p_fixed + p_var
            p_in = p_out + p_total_losses
            
            # Efficiency
            if p_in > 0:
                efficiency = p_out / p_in
            else:
                efficiency = 0
                
            # Power Factor approximation (PF drops significantly at low loads)
            # Simple model: pf = pf_nom * (0.2 + 0.8 * load)
            pf = self.pf_nominal * (0.3 + 0.7 * load)
            
            # Current calculation
            if load == 0:
                # No load current is approx 30-40% of nominal
                current = self.i_nominal * 0.35
            else:
                current = p_in / (np.sqrt(3) * self.v_nominal * pf)
                
            results.append({
                'load': load,
                'p_out_kw': p_out / 1000,
                'p_in_kw': p_in / 1000,
                'losses_kw': p_total_losses / 1000,
                'efficiency': efficiency,
                'power_factor': pf,
                'current_a': current
            })
            
        return results

if __name__ == "__main__":
    # Test simulation
    motor = InductionMotor("Test Motor", 30, 400, 4, 'IE3')
    loads = np.linspace(0, 1, 11)
    res = motor.simulate(loads)
    print(f"Simulation for {motor.name} complete.")
    for r in res:
        print(f"Load: {r['load']:.1f}, Eff: {r['efficiency']:.3f}, PF: {r['power_factor']:.3f}")
