"""
Phase 4: Circuit Optimization Module
This module calculates optimum Area, Maximum Power, and Optimum maximum bit rate
for the complete circuit implementation
"""

from typing import Dict, List, Tuple
from parameters import TechnologyParameters, GeometricalParameters, PhysicalParameters
from gate_characteristics import GateCharacteristics
from kmap_simplification import KarnaughMap3


class CircuitOptimizer:
    """
    Optimize circuit implementation by calculating:
    1. Optimum Area
    2. Maximum Power Consumption
    3. Optimum Maximum Bit Rate
    """
    
    def __init__(self, tech_params: TechnologyParameters,
                 geom_params: GeometricalParameters,
                 phys_params: PhysicalParameters):
        self.tech = tech_params
        self.geom = geom_params
        self.phys = phys_params
        self.gate_calc = GateCharacteristics(tech_params, geom_params, phys_params)
        
    def calculate_circuit_implementation(self, minterms: List[int], 
                                        var_names: List[str] = None,
                                        frequency: float = 1e9) -> Dict:
        """
        Calculate complete circuit implementation from minterms
        Args:
            minterms: List of minterms for the logic function
            var_names: Variable names (default: ['A', 'B', 'C'])
            frequency: Operating frequency in Hz
        Returns:
            Dictionary with complete analysis
        """
        # Phase 3: Simplify using K-map
        kmap = KarnaughMap3(var_names)
        minimized = kmap.minimize_sum_of_minterms(minterms)
        sop_impl = kmap.get_sop_implementation(minterms)
        
        if minimized['expression'] in ['0', '1']:
            # Trivial cases
            return {
                'logic_function': minimized['expression'],
                'minterms': minterms,
                'minimized_expression': minimized['expression'],
                'total_area': 0,
                'total_power': 0,
                'critical_path_delay': 0,
                'max_bit_rate': float('inf') if minimized['expression'] == '1' else 0,
                'gate_count': 0,
                'gates_breakdown': {}
            }
        
        # Calculate implementation using actual gates
        return self._calculate_sop_implementation(minimized, sop_impl, frequency)
    
    def _calculate_sop_implementation(self, minimized: Dict, sop_impl: Dict, 
                                     frequency: float) -> Dict:
        """
        Calculate SOP implementation metrics using NAND/NOR gates
        We'll implement using:
        - NOT gates for complements
        - AND gates (implemented as NAND + NOT)
        - OR gates (implemented as NOR + NOT)
        """
        # Check if expression is a single variable or complement
        expr = minimized['expression']
        if expr in ['A', 'B', 'C'] or "'" in expr and len(expr) <= 2:
            # Single variable - no gates needed (just wire) or single NOT
            if "'" in expr:
                # Single complement - need one NOT gate
                area, power, delay = self.gate_calc.not_gate(frequency)
                return self._create_result_dict(minimized, frequency, area, power, delay, 
                                                {'NOT': 1, 'AND': 0, 'OR': 0, 'NAND': 0, 'NOR': 0},
                                                [{'type': 'NOT', 'inputs': 1, 'area': area, 'power': power, 'delay': delay}])
            else:
                # Single variable - direct connection, no gates
                return self._create_result_dict(minimized, frequency, 0, 0, 0,
                                                {'NOT': 0, 'AND': 0, 'OR': 0, 'NAND': 0, 'NOR': 0}, [])
        
        total_area = 0
        total_power = 0
        max_delay = 0
        gates_used = {
            'NOT': 0,
            'AND': 0,
            'OR': 0,
            'NAND': 0,
            'NOR': 0
        }
        
        gate_details = []
        
        # NOT gates for input complements
        num_not_gates = sop_impl['not_gates']
        for i in range(num_not_gates):
            area, power, delay = self.gate_calc.not_gate(frequency)
            total_area += area
            total_power += power
            gates_used['NOT'] += 1
            gate_details.append({
                'type': 'NOT',
                'inputs': 1,
                'area': area,
                'power': power,
                'delay': delay
            })
        
        # Process AND gates (product terms)
        and_delays = []
        for gate_info in sop_impl['gates']:
            if gate_info['type'] == 'AND':
                n_inputs = gate_info['inputs']
                # Implement AND using NAND + NOT
                # NAND gate
                area_nand, power_nand, delay_nand = self.gate_calc.nand_gate(n_inputs, frequency)
                total_area += area_nand
                total_power += power_nand
                gates_used['NAND'] += 1
                
                # NOT gate after NAND to get AND
                area_not, power_not, delay_not = self.gate_calc.not_gate(frequency)
                total_area += area_not
                total_power += power_not
                gates_used['NOT'] += 1
                
                # Total delay for this AND gate
                and_delay = delay_nand + delay_not
                and_delays.append(and_delay)
                
                gate_details.append({
                    'type': 'AND (NAND+NOT)',
                    'inputs': n_inputs,
                    'area': area_nand + area_not,
                    'power': power_nand + power_not,
                    'delay': and_delay
                })
        
        # Process OR gate (sum of products)
        or_delay = 0
        for gate_info in sop_impl['gates']:
            if gate_info['type'] == 'OR':
                n_inputs = gate_info['inputs']
                # Implement OR using NOR + NOT
                # NOR gate
                area_nor, power_nor, delay_nor = self.gate_calc.nor_gate(n_inputs, frequency)
                total_area += area_nor
                total_power += power_nor
                gates_used['NOR'] += 1
                
                # NOT gate after NOR to get OR
                area_not, power_not, delay_not = self.gate_calc.not_gate(frequency)
                total_area += area_not
                total_power += power_not
                gates_used['NOT'] += 1
                
                # Total delay for OR gate
                or_delay = delay_nor + delay_not
                
                gate_details.append({
                    'type': 'OR (NOR+NOT)',
                    'inputs': n_inputs,
                    'area': area_nor + area_not,
                    'power': power_nor + power_not,
                    'delay': or_delay
                })
        
        # Calculate critical path delay
        # Path: NOT (input complement) -> AND gate -> OR gate
        not_delay = 0
        if num_not_gates > 0:
            _, _, not_delay = self.gate_calc.not_gate(frequency)
        
        and_delay = max(and_delays) if and_delays else 0
        
        critical_path_delay = not_delay + and_delay + or_delay
        
        # Calculate maximum bit rate
        # Bit rate = 1 / (2 * critical_path_delay)
        # Factor of 2 accounts for setup/hold times and rise/fall times
        if critical_path_delay > 0:
            max_bit_rate = 1.0 / (2 * critical_path_delay)
        else:
            max_bit_rate = float('inf')
        
        # Total gate count
        total_gates = sum(gates_used.values())
        
        return self._create_result_dict(minimized, frequency, total_area, total_power,
                                       critical_path_delay, gates_used, gate_details)
    
    def _create_result_dict(self, minimized: Dict, frequency: float, total_area: float,
                           total_power: float, critical_path_delay: float, 
                           gates_used: Dict, gate_details: list) -> Dict:
        """Helper method to create result dictionary"""
        if critical_path_delay > 0:
            max_bit_rate = 1.0 / (2 * critical_path_delay)
        else:
            max_bit_rate = float('inf')
        
        total_gates = sum(gates_used.values())
        
        return {
            'minterms': minimized['minterms'],
            'minimized_expression': minimized['expression'],
            'prime_implicants': minimized['prime_implicants'],
            'num_product_terms': minimized['num_terms'],
            'num_literals': minimized['num_literals'],
            
            # Circuit metrics
            'total_area_um2': total_area,
            'total_power_W': total_power,
            'total_power_mW': total_power * 1e3,
            'total_power_uW': total_power * 1e6,
            'critical_path_delay_s': critical_path_delay,
            'critical_path_delay_ns': critical_path_delay * 1e9,
            'critical_path_delay_us': critical_path_delay * 1e6,
            'max_bit_rate_Hz': max_bit_rate,
            'max_bit_rate_bps': max_bit_rate,
            'max_bit_rate_kbps': max_bit_rate / 1e3,
            'max_bit_rate_Mbps': max_bit_rate / 1e6,
            'max_bit_rate_Gbps': max_bit_rate / 1e9,
            
            # Gate count
            'total_gates': total_gates,
            'gates_breakdown': gates_used,
            'gate_details': gate_details,
            
            # Operating conditions
            'operating_frequency_Hz': frequency,
            'operating_frequency_MHz': frequency / 1e6,
            'operating_frequency_GHz': frequency / 1e9,
        }
    
    def compare_implementations(self, minterms: List[int], 
                               frequencies: List[float] = None) -> Dict:
        """
        Compare circuit implementations at different frequencies
        Args:
            minterms: Logic function minterms
            frequencies: List of frequencies to test (default: [100MHz, 1GHz, 10GHz])
        Returns:
            Comparison results
        """
        if frequencies is None:
            frequencies = [1e8, 1e9, 1e10]  # 100 MHz, 1 GHz, 10 GHz
        
        results = []
        for freq in frequencies:
            impl = self.calculate_circuit_implementation(minterms, frequency=freq)
            results.append(impl)
        
        return {
            'minterms': minterms,
            'frequencies_tested': frequencies,
            'implementations': results,
            'optimal_frequency_for_power': min(results, key=lambda x: x['total_power_W'])['operating_frequency_Hz'],
            'highest_bit_rate': max(results, key=lambda x: x['max_bit_rate_Hz'])['max_bit_rate_Hz'],
        }
    
    def optimize_for_area(self, minterms: List[int]) -> Dict:
        """
        Find implementation that minimizes area
        Returns optimized circuit details
        """
        # For area optimization, we use the minimized SOP form
        # which already minimizes gate count
        impl = self.calculate_circuit_implementation(minterms, frequency=1e9)
        
        return {
            'optimization_target': 'area',
            'optimized_area_um2': impl['total_area_um2'],
            'power_at_1GHz_mW': impl['total_power_mW'],
            'max_bit_rate_Gbps': impl['max_bit_rate_Gbps'],
            'gate_count': impl['total_gates'],
            'implementation': impl
        }
    
    def optimize_for_power(self, minterms: List[int], 
                          target_frequency: float = None) -> Dict:
        """
        Find implementation that minimizes power consumption
        Args:
            minterms: Logic function
            target_frequency: Target operating frequency (if None, finds optimal)
        Returns:
            Optimized circuit details
        """
        if target_frequency is None:
            # Test multiple frequencies and find minimum power
            test_freqs = [1e6, 1e7, 1e8, 5e8, 1e9]
            results = []
            for freq in test_freqs:
                impl = self.calculate_circuit_implementation(minterms, frequency=freq)
                results.append((freq, impl['total_power_W'], impl))
            
            # Find frequency with minimum power
            optimal = min(results, key=lambda x: x[1])
            target_frequency = optimal[0]
            impl = optimal[2]
        else:
            impl = self.calculate_circuit_implementation(minterms, frequency=target_frequency)
        
        return {
            'optimization_target': 'power',
            'optimal_frequency_Hz': target_frequency,
            'optimal_frequency_MHz': target_frequency / 1e6,
            'minimized_power_W': impl['total_power_W'],
            'minimized_power_mW': impl['total_power_mW'],
            'area_um2': impl['total_area_um2'],
            'max_bit_rate_Gbps': impl['max_bit_rate_Gbps'],
            'implementation': impl
        }
    
    def optimize_for_speed(self, minterms: List[int]) -> Dict:
        """
        Find implementation that maximizes bit rate (minimizes delay)
        Returns optimized circuit details
        """
        # For speed optimization, operate at highest practical frequency
        # Test at very high frequency
        impl = self.calculate_circuit_implementation(minterms, frequency=1e10)  # 10 GHz
        
        return {
            'optimization_target': 'speed',
            'max_bit_rate_Hz': impl['max_bit_rate_Hz'],
            'max_bit_rate_Gbps': impl['max_bit_rate_Gbps'],
            'critical_path_delay_ns': impl['critical_path_delay_ns'],
            'area_um2': impl['total_area_um2'],
            'power_at_10GHz_mW': impl['total_power_mW'],
            'implementation': impl
        }


if __name__ == "__main__":
    from parameters import create_default_parameters
    
    # Test circuit optimization
    extractor = create_default_parameters()
    extractor.validate_all()
    
    optimizer = CircuitOptimizer(
        extractor.tech_params,
        extractor.geom_params,
        extractor.phys_params
    )
    
    print("=== Circuit Optimization Example ===\n")
    print("Logic Function: F(A,B,C) = Σ(1, 3, 5, 7)")
    print("This represents: F = B")
    print()
    
    minterms = [1, 3, 5, 7]
    
    # Calculate implementation at 1 GHz
    impl = optimizer.calculate_circuit_implementation(minterms, frequency=1e9)
    
    print(f"Minimized Expression: {impl['minimized_expression']}")
    print(f"Prime Implicants: {impl['prime_implicants']}")
    print()
    
    print("=== Circuit Metrics at 1 GHz ===")
    print(f"Total Area: {impl['total_area_um2']:.6f} µm²")
    print(f"Total Power: {impl['total_power_mW']:.6f} mW")
    print(f"Critical Path Delay: {impl['critical_path_delay_ns']:.6f} ns")
    print(f"Maximum Bit Rate: {impl['max_bit_rate_Gbps']:.3f} Gbps")
    print(f"Total Gates: {impl['total_gates']}")
    print(f"Gate Breakdown: {impl['gates_breakdown']}")
    print()
    
    # Optimization for different objectives
    print("=== Area Optimization ===")
    area_opt = optimizer.optimize_for_area(minterms)
    print(f"Optimized Area: {area_opt['optimized_area_um2']:.6f} µm²")
    print(f"Gate Count: {area_opt['gate_count']}")
    print()
    
    print("=== Power Optimization ===")
    power_opt = optimizer.optimize_for_power(minterms)
    print(f"Optimal Frequency: {power_opt['optimal_frequency_MHz']:.3f} MHz")
    print(f"Minimized Power: {power_opt['minimized_power_mW']:.6f} mW")
    print()
    
    print("=== Speed Optimization ===")
    speed_opt = optimizer.optimize_for_speed(minterms)
    print(f"Maximum Bit Rate: {speed_opt['max_bit_rate_Gbps']:.3f} Gbps")
    print(f"Critical Path Delay: {speed_opt['critical_path_delay_ns']:.6f} ns")
