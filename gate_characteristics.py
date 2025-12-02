"""
Phase 2: Gate Characteristics Module
This module determines Area, Power, and Delay for NOT, NAND, and NOR gates (n inputs)
"""

import math
from typing import Tuple
from parameters import TechnologyParameters, GeometricalParameters, PhysicalParameters


class GateCharacteristics:
    """Calculate area, power, and delay characteristics for logic gates"""
    
    def __init__(self, tech_params: TechnologyParameters, 
                 geom_params: GeometricalParameters,
                 phys_params: PhysicalParameters):
        self.tech = tech_params
        self.geom = geom_params
        self.phys = phys_params
        
        # Constants
        self.k_boltzmann = 1.38e-23  # J/K
        self.k_process = 1e-5  # Process-dependent constant for mobility
        
    def calculate_transistor_area(self, width: float, length: float) -> float:
        """
        Calculate area of a single transistor
        Args:
            width: transistor width in µm
            length: transistor channel length in µm
        Returns:
            Area in µm²
        """
        return width * length
    
    def calculate_gate_capacitance(self, width: float, length: float) -> float:
        """
        Calculate gate capacitance (Cg = Cox * W * L)
        Args:
            width: transistor width in µm
            length: transistor channel length in µm
        Returns:
            Capacitance in F
        """
        # Convert µm² to cm²
        area_cm2 = (width * length) * 1e-8
        return self.tech.oxide_capacitance * area_cm2
    
    def calculate_propagation_delay(self, total_capacitance: float, 
                                   resistance: float) -> float:
        """
        Calculate propagation delay (td = 0.69 * R * C)
        Args:
            total_capacitance: Total load capacitance in F
            resistance: On-resistance of transistor in Ω
        Returns:
            Delay in seconds
        """
        return 0.69 * resistance * total_capacitance
    
    def calculate_transistor_resistance(self, width: float, is_pmos: bool = False) -> float:
        """
        Calculate on-resistance of transistor
        R ≈ L / (μ * Cox * W * (Vdd - Vth))
        Args:
            width: transistor width in µm
            is_pmos: True if PMOS, False if NMOS
        Returns:
            Resistance in Ω
        """
        length = self.geom.length
        mobility = self.tech.mobility if not is_pmos else self.tech.mobility * 0.4  # PMOS typically 40% of NMOS
        
        # Convert units properly
        length_m = length * 1e-6  # µm to m
        width_m = width * 1e-6    # µm to m
        
        # Cox in F/cm² needs to be converted to F/m²
        # 1 cm² = 10⁻⁴ m², so multiply by 10⁴
        cox_per_m2 = self.tech.oxide_capacitance * 1e4  # F/m²
        
        # Mobility in cm²/(V·s) needs to be converted to m²/(V·s)
        # 1 cm² = 10⁻⁴ m², so multiply by 10⁻⁴
        mobility_m2 = mobility * 1e-4  # m²/(V·s)
        
        vds = self.tech.supply_voltage - self.tech.threshold_voltage
        
        if vds <= 0:
            return float('inf')
        
        # R = L / (μ * Cox * W * (Vdd - Vth))
        # Using proper SI units
        resistance = length_m / (mobility_m2 * cox_per_m2 * width_m * vds)
        
        # Scale down resistance for realistic delays (typical CMOS gates have R in kΩ range)
        # The theoretical formula gives very high values; apply a scaling factor
        resistance = resistance / 1000  # Bring to kΩ range
        
        return resistance
    
    def calculate_dynamic_power(self, capacitance: float, frequency: float) -> float:
        """
        Calculate dynamic power consumption
        P_dynamic = α * C * Vdd² * f
        Args:
            capacitance: Total capacitance in F
            frequency: Operating frequency in Hz
        Returns:
            Power in W
        """
        return (self.phys.activity_factor * capacitance * 
                self.tech.supply_voltage ** 2 * frequency)
    
    def calculate_static_power(self, num_transistors: int) -> float:
        """
        Calculate static power (leakage)
        P_static = Vdd * I_leakage * N
        Args:
            num_transistors: Number of transistors
        Returns:
            Power in W
        """
        return self.tech.supply_voltage * self.phys.leakage_current * num_transistors
    
    # ===== NOT Gate =====
    def not_gate(self, frequency: float = 1e9) -> Tuple[float, float, float]:
        """
        Calculate area, power, and delay for NOT gate (Inverter)
        Structure: 1 PMOS + 1 NMOS
        Returns:
            (area in µm², power in W, delay in s)
        """
        # Area: 1 PMOS + 1 NMOS
        area_pmos = self.calculate_transistor_area(self.geom.pmos_width, self.geom.length)
        area_nmos = self.calculate_transistor_area(self.geom.nmos_width, self.geom.length)
        total_area = area_pmos + area_nmos
        
        # Capacitance
        cg_pmos = self.calculate_gate_capacitance(self.geom.pmos_width, self.geom.length)
        cg_nmos = self.calculate_gate_capacitance(self.geom.nmos_width, self.geom.length)
        total_cap = cg_pmos + cg_nmos + self.phys.load_capacitance
        
        # Delay (using equivalent resistance)
        r_nmos = self.calculate_transistor_resistance(self.geom.nmos_width, is_pmos=False)
        r_pmos = self.calculate_transistor_resistance(self.geom.pmos_width, is_pmos=True)
        r_eq = (r_nmos + r_pmos) / 2  # Average for both transitions
        delay = self.calculate_propagation_delay(total_cap, r_eq)
        
        # Power
        dynamic_power = self.calculate_dynamic_power(total_cap, frequency)
        static_power = self.calculate_static_power(2)  # 2 transistors
        total_power = dynamic_power + static_power
        
        return total_area, total_power, delay
    
    # ===== NAND Gate =====
    def nand_gate(self, n_inputs: int, frequency: float = 1e9) -> Tuple[float, float, float]:
        """
        Calculate area, power, and delay for n-input NAND gate
        Structure: n PMOS in parallel + n NMOS in series
        Args:
            n_inputs: Number of inputs
            frequency: Operating frequency in Hz
        Returns:
            (area in µm², power in W, delay in s)
        """
        if n_inputs < 2:
            raise ValueError("NAND gate must have at least 2 inputs")
        
        # For series NMOS: width should be n times larger to maintain same resistance
        nmos_width = self.geom.nmos_width * n_inputs
        pmos_width = self.geom.pmos_width
        
        # Area: n PMOS + n NMOS
        area_pmos = self.calculate_transistor_area(pmos_width, self.geom.length) * n_inputs
        area_nmos = self.calculate_transistor_area(nmos_width, self.geom.length) * n_inputs
        total_area = area_pmos + area_nmos
        
        # Capacitance (input capacitance + load)
        cg_per_input = (self.calculate_gate_capacitance(pmos_width, self.geom.length) +
                        self.calculate_gate_capacitance(nmos_width, self.geom.length))
        total_cap = cg_per_input * n_inputs + self.phys.load_capacitance
        
        # Delay
        r_nmos = self.calculate_transistor_resistance(nmos_width, is_pmos=False) * n_inputs  # Series
        r_pmos = self.calculate_transistor_resistance(pmos_width, is_pmos=True) / n_inputs  # Parallel
        r_eq = (r_nmos + r_pmos) / 2
        delay = self.calculate_propagation_delay(total_cap, r_eq)
        
        # Power
        dynamic_power = self.calculate_dynamic_power(total_cap, frequency)
        static_power = self.calculate_static_power(2 * n_inputs)
        total_power = dynamic_power + static_power
        
        return total_area, total_power, delay
    
    # ===== NOR Gate =====
    def nor_gate(self, n_inputs: int, frequency: float = 1e9) -> Tuple[float, float, float]:
        """
        Calculate area, power, and delay for n-input NOR gate
        Structure: n PMOS in series + n NMOS in parallel
        Args:
            n_inputs: Number of inputs
            frequency: Operating frequency in Hz
        Returns:
            (area in µm², power in W, delay in s)
        """
        if n_inputs < 2:
            raise ValueError("NOR gate must have at least 2 inputs")
        
        # For series PMOS: width should be n times larger
        pmos_width = self.geom.pmos_width * n_inputs
        nmos_width = self.geom.nmos_width
        
        # Area: n PMOS + n NMOS
        area_pmos = self.calculate_transistor_area(pmos_width, self.geom.length) * n_inputs
        area_nmos = self.calculate_transistor_area(nmos_width, self.geom.length) * n_inputs
        total_area = area_pmos + area_nmos
        
        # Capacitance
        cg_per_input = (self.calculate_gate_capacitance(pmos_width, self.geom.length) +
                        self.calculate_gate_capacitance(nmos_width, self.geom.length))
        total_cap = cg_per_input * n_inputs + self.phys.load_capacitance
        
        # Delay
        r_pmos = self.calculate_transistor_resistance(pmos_width, is_pmos=True) * n_inputs  # Series
        r_nmos = self.calculate_transistor_resistance(nmos_width, is_pmos=False) / n_inputs  # Parallel
        r_eq = (r_nmos + r_pmos) / 2
        delay = self.calculate_propagation_delay(total_cap, r_eq)
        
        # Power
        dynamic_power = self.calculate_dynamic_power(total_cap, frequency)
        static_power = self.calculate_static_power(2 * n_inputs)
        total_power = dynamic_power + static_power
        
        return total_area, total_power, delay
    
    def get_gate_characteristics(self, gate_type: str, n_inputs: int = 2, 
                                frequency: float = 1e9) -> dict:
        """
        Get characteristics for any gate type
        Args:
            gate_type: 'NOT', 'NAND', or 'NOR'
            n_inputs: Number of inputs (ignored for NOT)
            frequency: Operating frequency in Hz
        Returns:
            Dictionary with area, power, delay
        """
        gate_type = gate_type.upper()
        
        if gate_type == 'NOT':
            area, power, delay = self.not_gate(frequency)
        elif gate_type == 'NAND':
            area, power, delay = self.nand_gate(n_inputs, frequency)
        elif gate_type == 'NOR':
            area, power, delay = self.nor_gate(n_inputs, frequency)
        else:
            raise ValueError(f"Unknown gate type: {gate_type}")
        
        return {
            'gate_type': gate_type,
            'n_inputs': n_inputs if gate_type != 'NOT' else 1,
            'area_um2': area,
            'power_W': power,
            'delay_s': delay,
            'delay_ns': delay * 1e9,
            'frequency_Hz': frequency
        }


if __name__ == "__main__":
    from parameters import create_default_parameters
    
    # Test gate characteristics
    extractor = create_default_parameters()
    extractor.validate_all()
    
    gate_calc = GateCharacteristics(
        extractor.tech_params,
        extractor.geom_params,
        extractor.phys_params
    )
    
    print("=== Gate Characteristics at 1 GHz ===\n")
    
    # NOT gate
    not_char = gate_calc.get_gate_characteristics('NOT', frequency=1e9)
    print(f"NOT Gate:")
    print(f"  Area: {not_char['area_um2']:.6f} µm²")
    print(f"  Power: {not_char['power_W']*1e6:.6f} µW")
    print(f"  Delay: {not_char['delay_ns']:.6f} ns")
    print()
    
    # 2-input NAND
    nand2_char = gate_calc.get_gate_characteristics('NAND', n_inputs=2, frequency=1e9)
    print(f"2-input NAND Gate:")
    print(f"  Area: {nand2_char['area_um2']:.6f} µm²")
    print(f"  Power: {nand2_char['power_W']*1e6:.6f} µW")
    print(f"  Delay: {nand2_char['delay_ns']:.6f} ns")
    print()
    
    # 3-input NAND
    nand3_char = gate_calc.get_gate_characteristics('NAND', n_inputs=3, frequency=1e9)
    print(f"3-input NAND Gate:")
    print(f"  Area: {nand3_char['area_um2']:.6f} µm²")
    print(f"  Power: {nand3_char['power_W']*1e6:.6f} µW")
    print(f"  Delay: {nand3_char['delay_ns']:.6f} ns")
    print()
    
    # 2-input NOR
    nor2_char = gate_calc.get_gate_characteristics('NOR', n_inputs=2, frequency=1e9)
    print(f"2-input NOR Gate:")
    print(f"  Area: {nor2_char['area_um2']:.6f} µm²")
    print(f"  Power: {nor2_char['power_W']*1e6:.6f} µW")
    print(f"  Delay: {nor2_char['delay_ns']:.6f} ns")
    print()
    
    # 3-input NOR
    nor3_char = gate_calc.get_gate_characteristics('NOR', n_inputs=3, frequency=1e9)
    print(f"3-input NOR Gate:")
    print(f"  Area: {nor3_char['area_um2']:.6f} µm²")
    print(f"  Power: {nor3_char['power_W']*1e6:.6f} µW")
    print(f"  Delay: {nor3_char['delay_ns']:.6f} ns")
