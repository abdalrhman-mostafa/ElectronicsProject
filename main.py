"""
Main Application Entry Point
Electronics Project - Digital Circuit Optimizer
"""

from parameters import create_default_parameters, ParametersExtractor
from gate_characteristics import GateCharacteristics
from kmap_simplification import KarnaughMap3
from circuit_optimizer import CircuitOptimizer


def print_separator(title=""):
    """Print a formatted separator"""
    if title:
        print(f"\n{'=' * 80}")
        print(f"{title.center(80)}")
        print(f"{'=' * 80}\n")
    else:
        print(f"{'=' * 80}\n")


def demo_phase1():
    """Demo Phase 1: Parameters Extraction"""
    print_separator("Phase 1: Parameters Extraction")
    
    extractor = create_default_parameters()
    print("✓ Parameters extracted successfully!")
    print("\nTechnology Parameters:")
    tech = extractor.tech_params
    print(f"  Process Technology: {tech.process_technology} nm")
    print(f"  Supply Voltage: {tech.supply_voltage} V")
    print(f"  Threshold Voltage: {tech.threshold_voltage} V")
    print(f"  Mobility: {tech.mobility} cm²/(V·s)")
    print(f"  Oxide Capacitance: {tech.oxide_capacitance} F/cm²")
    
    print("\nGeometrical Parameters:")
    geom = extractor.geom_params
    print(f"  NMOS Width: {geom.nmos_width} µm")
    print(f"  PMOS Width: {geom.pmos_width} µm")
    print(f"  Channel Length: {geom.length} µm")
    
    print("\nPhysical Parameters:")
    phys = extractor.phys_params
    print(f"  Load Capacitance: {phys.load_capacitance} F")
    print(f"  Activity Factor: {phys.activity_factor}")
    
    return extractor


def demo_phase2(extractor):
    """Demo Phase 2: Gate Characteristics"""
    print_separator("Phase 2: Gate Characteristics")
    
    gate_calc = GateCharacteristics(
        extractor.tech_params,
        extractor.geom_params,
        extractor.phys_params
    )
    
    frequency = 1e9  # 1 GHz
    print(f"Operating Frequency: {frequency/1e9} GHz\n")
    
    # NOT gate
    not_char = gate_calc.get_gate_characteristics('NOT', frequency=frequency)
    print("NOT Gate:")
    print(f"  Area: {not_char['area_um2']:.6f} µm²")
    print(f"  Power: {not_char['power_W']*1e6:.6f} µW")
    print(f"  Delay: {not_char['delay_ns']:.6f} ns\n")
    
    # 2-input NAND
    nand2_char = gate_calc.get_gate_characteristics('NAND', n_inputs=2, frequency=frequency)
    print("2-input NAND Gate:")
    print(f"  Area: {nand2_char['area_um2']:.6f} µm²")
    print(f"  Power: {nand2_char['power_W']*1e6:.6f} µW")
    print(f"  Delay: {nand2_char['delay_ns']:.6f} ns\n")
    
    # 3-input NAND
    nand3_char = gate_calc.get_gate_characteristics('NAND', n_inputs=3, frequency=frequency)
    print("3-input NAND Gate:")
    print(f"  Area: {nand3_char['area_um2']:.6f} µm²")
    print(f"  Power: {nand3_char['power_W']*1e6:.6f} µW")
    print(f"  Delay: {nand3_char['delay_ns']:.6f} ns\n")
    
    # 2-input NOR
    nor2_char = gate_calc.get_gate_characteristics('NOR', n_inputs=2, frequency=frequency)
    print("2-input NOR Gate:")
    print(f"  Area: {nor2_char['area_um2']:.6f} µm²")
    print(f"  Power: {nor2_char['power_W']*1e6:.6f} µW")
    print(f"  Delay: {nor2_char['delay_ns']:.6f} ns\n")
    
    # 3-input NOR
    nor3_char = gate_calc.get_gate_characteristics('NOR', n_inputs=3, frequency=frequency)
    print("3-input NOR Gate:")
    print(f"  Area: {nor3_char['area_um2']:.6f} µm²")
    print(f"  Power: {nor3_char['power_W']*1e6:.6f} µW")
    print(f"  Delay: {nor3_char['delay_ns']:.6f} ns")


def demo_phase3():
    """Demo Phase 3: K-map Simplification"""
    print_separator("Phase 3: Karnaugh Map Simplification")
    
    kmap = KarnaughMap3(['A', 'B', 'C'])
    
    # Example 1: F = B
    print("Example 1: Sum of Minterms Σ(1, 3, 5, 7)")
    print("This represents: F = B")
    minterms1 = [1, 3, 5, 7]
    result1 = kmap.minimize_sum_of_minterms(minterms1)
    print(f"Minimized Expression: {result1['expression']}")
    print(f"Prime Implicants: {result1['prime_implicants']}")
    print(f"Number of terms: {result1['num_terms']}")
    print(f"Number of literals: {result1['num_literals']}\n")
    
    # Example 2: More complex function
    print("Example 2: Sum of Minterms Σ(0, 2, 5, 7)")
    minterms2 = [0, 2, 5, 7]
    result2 = kmap.minimize_sum_of_minterms(minterms2)
    print(f"Minimized Expression: {result2['expression']}")
    print(f"Prime Implicants: {result2['prime_implicants']}")
    print(f"Number of terms: {result2['num_terms']}")
    print(f"Number of literals: {result2['num_literals']}\n")
    
    # Example 3: SOP Implementation
    print("Example 3: SOP Implementation for Σ(1, 2, 3, 5, 7)")
    minterms3 = [1, 2, 3, 5, 7]
    result3 = kmap.minimize_sum_of_minterms(minterms3)
    impl3 = kmap.get_sop_implementation(minterms3)
    print(f"Expression: {result3['expression']}")
    print(f"Gate Implementation:")
    print(f"  NOT gates: {impl3['not_gates']}")
    print(f"  AND gates: {impl3['and_gates']}")
    print(f"  OR gates: {impl3['or_gates']}")
    print(f"  Total gates: {impl3['total_gates']}")
    print(f"  Logic levels: {impl3['levels']}")


def demo_phase4(extractor):
    """Demo Phase 4: Circuit Optimization"""
    print_separator("Phase 4: Circuit Optimization")
    
    optimizer = CircuitOptimizer(
        extractor.tech_params,
        extractor.geom_params,
        extractor.phys_params
    )
    
    # Example: More complex function
    print("Logic Function: F(A,B,C) = Σ(0, 2, 5, 7)")
    print("Minimized form will be calculated by K-map\n")
    
    minterms = [0, 2, 5, 7]
    
    # Standard implementation at 1 GHz
    print("Standard Implementation at 1 GHz:")
    impl = optimizer.calculate_circuit_implementation(minterms, frequency=1e9)
    print(f"Minimized Expression: {impl['minimized_expression']}")
    print(f"Total Area: {impl['total_area_um2']:.6f} µm²")
    print(f"Total Power: {impl['total_power_mW']:.6f} mW")
    print(f"Critical Path Delay: {impl['critical_path_delay_ns']:.3f} ns")
    print(f"Maximum Bit Rate: {impl['max_bit_rate_Mbps']:.3f} Mbps")
    print(f"Total Gates: {impl['total_gates']}")
    print(f"Gate Breakdown: {impl['gates_breakdown']}\n")
    
    # Area optimization
    print("Area Optimization:")
    area_opt = optimizer.optimize_for_area(minterms)
    print(f"Optimized Area: {area_opt['optimized_area_um2']:.6f} µm²")
    print(f"Power at 1 GHz: {area_opt['power_at_1GHz_mW']:.6f} mW")
    print(f"Max Bit Rate: {area_opt['max_bit_rate_Gbps']:.3f} Gbps")
    print(f"Gate Count: {area_opt['gate_count']}\n")
    
    # Power optimization
    print("Power Optimization:")
    power_opt = optimizer.optimize_for_power(minterms)
    print(f"Optimal Frequency: {power_opt['optimal_frequency_MHz']:.3f} MHz")
    print(f"Minimized Power: {power_opt['minimized_power_mW']:.6f} mW")
    print(f"Area: {power_opt['area_um2']:.6f} µm²")
    print(f"Max Bit Rate: {power_opt['max_bit_rate_Gbps']:.3f} Gbps\n")
    
    # Speed optimization
    print("Speed Optimization:")
    speed_opt = optimizer.optimize_for_speed(minterms)
    print(f"Maximum Bit Rate: {speed_opt['max_bit_rate_Gbps']:.3f} Gbps")
    print(f"Critical Path Delay: {speed_opt['critical_path_delay_ns']:.6f} ns")
    print(f"Area: {speed_opt['area_um2']:.6f} µm²")
    print(f"Power at 10 GHz: {speed_opt['power_at_10GHz_mW']:.6f} mW")


def main():
    """Main function - run all demos"""
    print("\n")
    print("╔" + "═" * 78 + "╗")
    print("║" + "Digital Circuit Optimizer - Electronics Project".center(78) + "║")
    print("║" + "4-Phase Implementation".center(78) + "║")
    print("╚" + "═" * 78 + "╝")
    
    try:
        # Phase 1: Parameters Extraction
        extractor = demo_phase1()
        
        # Phase 2: Gate Characteristics
        demo_phase2(extractor)
        
        # Phase 3: K-map Simplification
        demo_phase3()
        
        # Phase 4: Circuit Optimization
        demo_phase4(extractor)
        
        print_separator()
        print("✓ All phases completed successfully!")
        print("\nTo run the GUI application, execute: python gui.py")
        print("Or run individual modules to test specific phases.")
        
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
