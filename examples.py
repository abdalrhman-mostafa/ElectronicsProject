"""
Examples of using the Digital Circuit Optimizer
This file demonstrates various use cases and features
"""

from parameters import ParametersExtractor, create_default_parameters
from circuit_optimizer import CircuitOptimizer
from kmap_simplification import KarnaughMap3


def example1_simple_function():
    """Example 1: Simple logic function F = C"""
    print("\n" + "="*80)
    print("Example 1: Simple Function F(A,B,C) = Σ(1,3,5,7) = C")
    print("="*80 + "\n")
    
    # Create parameters
    extractor = create_default_parameters()
    
    # Create optimizer
    optimizer = CircuitOptimizer(
        extractor.tech_params,
        extractor.geom_params,
        extractor.phys_params
    )
    
    # Define function
    minterms = [1, 3, 5, 7]
    
    # Calculate implementation
    result = optimizer.calculate_circuit_implementation(minterms, frequency=1e9)
    
    print(f"Minimized Expression: {result['minimized_expression']}")
    print(f"Total Area: {result['total_area_um2']:.6f} µm²")
    print(f"Total Power: {result['total_power_mW']:.6f} mW")
    print(f"Max Bit Rate: {result['max_bit_rate_Gbps']:.3f} Gbps")
    print(f"Total Gates: {result['total_gates']}")


def example2_complex_function():
    """Example 2: More complex function"""
    print("\n" + "="*80)
    print("Example 2: Complex Function F(A,B,C) = Σ(0,2,5,7)")
    print("="*80 + "\n")
    
    extractor = create_default_parameters()
    optimizer = CircuitOptimizer(
        extractor.tech_params,
        extractor.geom_params,
        extractor.phys_params
    )
    
    minterms = [0, 2, 5, 7]
    
    result = optimizer.calculate_circuit_implementation(minterms, frequency=1e9)
    
    print(f"Minimized Expression: {result['minimized_expression']}")
    print(f"Prime Implicants: {result['prime_implicants']}")
    print(f"Total Area: {result['total_area_um2']:.6f} µm²")
    print(f"Total Power: {result['total_power_mW']:.6f} mW")
    print(f"Critical Path Delay: {result['critical_path_delay_ns']:.3f} ns")
    print(f"Max Bit Rate: {result['max_bit_rate_Gbps']:.3f} Gbps")
    print(f"\nGate Breakdown: {result['gates_breakdown']}")


def example3_custom_parameters():
    """Example 3: Using custom parameters"""
    print("\n" + "="*80)
    print("Example 3: Custom Technology Parameters (90nm process)")
    print("="*80 + "\n")
    
    # Create custom parameters
    extractor = ParametersExtractor()
    
    # 90nm technology
    extractor.set_technology_parameters(
        process_technology=90,
        supply_voltage=1.2,
        threshold_voltage=0.45,
        mobility=350,
        oxide_capacitance=1.2e-14,
        temperature=300
    )
    
    extractor.set_geometrical_parameters(
        min_width=0.09,
        min_length=0.09,
        nmos_width=0.36,
        pmos_width=0.72,
        length=0.09
    )
    
    extractor.set_physical_parameters(
        load_capacitance=2e-15,
        wire_capacitance=2e-16,
        leakage_current=5e-13,
        activity_factor=0.5
    )
    
    optimizer = CircuitOptimizer(
        extractor.tech_params,
        extractor.geom_params,
        extractor.phys_params
    )
    
    minterms = [1, 2, 3, 5, 7]
    result = optimizer.calculate_circuit_implementation(minterms, frequency=1e9)
    
    print(f"Process: {extractor.tech_params.process_technology} nm")
    print(f"Supply Voltage: {extractor.tech_params.supply_voltage} V")
    print(f"\nMinimized Expression: {result['minimized_expression']}")
    print(f"Total Area: {result['total_area_um2']:.6f} µm²")
    print(f"Total Power: {result['total_power_mW']:.6f} mW")
    print(f"Max Bit Rate: {result['max_bit_rate_Gbps']:.3f} Gbps")


def example4_optimization_comparison():
    """Example 4: Compare different optimization strategies"""
    print("\n" + "="*80)
    print("Example 4: Optimization Strategy Comparison")
    print("="*80 + "\n")
    
    extractor = create_default_parameters()
    optimizer = CircuitOptimizer(
        extractor.tech_params,
        extractor.geom_params,
        extractor.phys_params
    )
    
    minterms = [0, 1, 3, 5, 6, 7]
    
    print("Function: F(A,B,C) = Σ(0,1,3,5,6,7)")
    print("\nOptimization Results:\n")
    
    # Area optimization
    area_opt = optimizer.optimize_for_area(minterms)
    print("Area Optimization:")
    print(f"  Area: {area_opt['optimized_area_um2']:.6f} µm²")
    print(f"  Power: {area_opt['power_at_1GHz_mW']:.6f} mW")
    print(f"  Bit Rate: {area_opt['max_bit_rate_Gbps']:.3f} Gbps")
    print(f"  Gate Count: {area_opt['gate_count']}\n")
    
    # Power optimization
    power_opt = optimizer.optimize_for_power(minterms)
    print("Power Optimization:")
    print(f"  Optimal Frequency: {power_opt['optimal_frequency_MHz']:.3f} MHz")
    print(f"  Power: {power_opt['minimized_power_mW']:.6f} mW")
    print(f"  Area: {power_opt['area_um2']:.6f} µm²")
    print(f"  Bit Rate: {power_opt['max_bit_rate_Gbps']:.3f} Gbps\n")
    
    # Speed optimization
    speed_opt = optimizer.optimize_for_speed(minterms)
    print("Speed Optimization:")
    print(f"  Max Bit Rate: {speed_opt['max_bit_rate_Gbps']:.3f} Gbps")
    print(f"  Delay: {speed_opt['critical_path_delay_ns']:.3f} ns")
    print(f"  Area: {speed_opt['area_um2']:.6f} µm²")
    print(f"  Power (at 10GHz): {speed_opt['power_at_10GHz_mW']:.6f} mW")


def example5_kmap_only():
    """Example 5: Using K-map simplification independently"""
    print("\n" + "="*80)
    print("Example 5: K-map Simplification (without circuit implementation)")
    print("="*80 + "\n")
    
    kmap = KarnaughMap3(['X', 'Y', 'Z'])
    
    # Test multiple functions
    test_cases = [
        ([0, 1, 2, 3], "Half of the truth table"),
        ([1, 3, 5, 7], "Single variable"),
        ([0, 2, 4, 6], "Another single variable"),
        ([1, 2, 3, 5, 7], "Multiple terms"),
    ]
    
    for minterms, description in test_cases:
        print(f"\nΣ{minterms} - {description}")
        result = kmap.minimize_sum_of_minterms(minterms)
        print(f"  Expression: {result['expression']}")
        print(f"  Prime Implicants: {result['prime_implicants']}")
        print(f"  Terms: {result['num_terms']}, Literals: {result['num_literals']}")


def example6_frequency_sweep():
    """Example 6: Analyze circuit at different frequencies"""
    print("\n" + "="*80)
    print("Example 6: Frequency Sweep Analysis")
    print("="*80 + "\n")
    
    extractor = create_default_parameters()
    optimizer = CircuitOptimizer(
        extractor.tech_params,
        extractor.geom_params,
        extractor.phys_params
    )
    
    minterms = [1, 2, 3, 5, 7]
    frequencies = [100e6, 500e6, 1e9, 5e9, 10e9]  # 100MHz to 10GHz
    
    print("Function: F(A,B,C) = Σ(1,2,3,5,7)")
    print(f"Expression will be: C + A'·B\n")
    print(f"{'Frequency':>12} | {'Area (µm²)':>12} | {'Power (mW)':>12} | {'Bit Rate (Gbps)':>16}")
    print("-" * 60)
    
    for freq in frequencies:
        result = optimizer.calculate_circuit_implementation(minterms, frequency=freq)
        freq_label = f"{freq/1e9:.1f} GHz" if freq >= 1e9 else f"{freq/1e6:.0f} MHz"
        print(f"{freq_label:>12} | {result['total_area_um2']:>12.6f} | "
              f"{result['total_power_mW']:>12.6f} | {result['max_bit_rate_Gbps']:>16.3f}")


def example7_maxterms():
    """Example 7: Using Product of Maxterms"""
    print("\n" + "="*80)
    print("Example 7: Product of Maxterms")
    print("="*80 + "\n")
    
    kmap = KarnaughMap3(['A', 'B', 'C'])
    
    # Product of maxterms Π(0,2,4,6)
    # This is equivalent to sum of minterms Σ(1,3,5,7)
    maxterms = [0, 2, 4, 6]
    print(f"Product of Maxterms: Π{maxterms}")
    
    result = kmap.minimize_product_of_maxterms(maxterms)
    print(f"Equivalent Minterms: Σ{result['minterms']}")
    print(f"Minimized Expression: {result['expression']}")
    print(f"Prime Implicants: {result['prime_implicants']}")
    
    # Now implement as circuit
    extractor = create_default_parameters()
    optimizer = CircuitOptimizer(
        extractor.tech_params,
        extractor.geom_params,
        extractor.phys_params
    )
    
    impl = optimizer.calculate_circuit_implementation(result['minterms'], frequency=1e9)
    print(f"\nCircuit Implementation:")
    print(f"  Total Area: {impl['total_area_um2']:.6f} µm²")
    print(f"  Total Power: {impl['total_power_mW']:.6f} mW")
    print(f"  Total Gates: {impl['total_gates']}")


def main():
    """Run all examples"""
    print("\n")
    print("╔" + "═" * 78 + "╗")
    print("║" + "Digital Circuit Optimizer - Usage Examples".center(78) + "║")
    print("╚" + "═" * 78 + "╝")
    
    examples = [
        ("Simple Function", example1_simple_function),
        ("Complex Function", example2_complex_function),
        ("Custom Parameters", example3_custom_parameters),
        ("Optimization Comparison", example4_optimization_comparison),
        ("K-map Only", example5_kmap_only),
        ("Frequency Sweep", example6_frequency_sweep),
        ("Product of Maxterms", example7_maxterms),
    ]
    
    for i, (name, func) in enumerate(examples, 1):
        try:
            func()
        except Exception as e:
            print(f"\nError in {name}: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "="*80)
    print("All examples completed!")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
