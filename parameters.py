"""
Phase 1: Parameters Extraction Module
This module handles extraction and storage of technology, geometrical, and physical parameters
"""

from dataclasses import dataclass
from typing import Dict, Optional


@dataclass
class TechnologyParameters:
    """Technology parameters for the fabrication process"""
    process_technology: float  # nm (e.g., 45nm, 90nm)
    supply_voltage: float  # V (Vdd)
    threshold_voltage: float  # V (Vth)
    mobility: float  # cm²/(V·s) - carrier mobility
    oxide_capacitance: float  # F/cm² (Cox)
    temperature: float = 300  # K (default room temperature)
    
    def __post_init__(self):
        """Validate parameters"""
        if self.supply_voltage <= 0:
            raise ValueError("Supply voltage must be positive")
        if self.process_technology <= 0:
            raise ValueError("Process technology must be positive")


@dataclass
class GeometricalParameters:
    """Geometrical parameters for transistor sizing"""
    min_width: float  # µm - minimum transistor width
    min_length: float  # µm - minimum transistor length
    nmos_width: float  # µm - NMOS transistor width
    pmos_width: float  # µm - PMOS transistor width
    length: float  # µm - channel length
    
    def __post_init__(self):
        """Validate parameters"""
        if self.length < self.min_length:
            raise ValueError(f"Length {self.length} cannot be less than minimum length {self.min_length}")
        if self.nmos_width < self.min_width or self.pmos_width < self.min_width:
            raise ValueError("Transistor widths cannot be less than minimum width")
    
    def get_aspect_ratio_nmos(self) -> float:
        """Calculate W/L ratio for NMOS"""
        return self.nmos_width / self.length
    
    def get_aspect_ratio_pmos(self) -> float:
        """Calculate W/L ratio for PMOS"""
        return self.pmos_width / self.length


@dataclass
class PhysicalParameters:
    """Physical parameters for power and delay calculations"""
    load_capacitance: float  # F - output load capacitance
    wire_capacitance: float  # F/µm - capacitance per unit length
    leakage_current: float  # A - leakage current per transistor
    activity_factor: float = 0.5  # switching activity factor (0 to 1)
    
    def __post_init__(self):
        """Validate parameters"""
        if not 0 <= self.activity_factor <= 1:
            raise ValueError("Activity factor must be between 0 and 1")
        if self.load_capacitance < 0:
            raise ValueError("Load capacitance must be non-negative")


class ParametersExtractor:
    """Main class for extracting and managing all parameters"""
    
    def __init__(self):
        self.tech_params: Optional[TechnologyParameters] = None
        self.geom_params: Optional[GeometricalParameters] = None
        self.phys_params: Optional[PhysicalParameters] = None
    
    def set_technology_parameters(self, **kwargs) -> None:
        """Set technology parameters"""
        self.tech_params = TechnologyParameters(**kwargs)
    
    def set_geometrical_parameters(self, **kwargs) -> None:
        """Set geometrical parameters"""
        self.geom_params = GeometricalParameters(**kwargs)
    
    def set_physical_parameters(self, **kwargs) -> None:
        """Set physical parameters"""
        self.phys_params = PhysicalParameters(**kwargs)
    
    def load_from_dict(self, params_dict: Dict) -> None:
        """Load all parameters from a dictionary"""
        if 'technology' in params_dict:
            self.set_technology_parameters(**params_dict['technology'])
        if 'geometrical' in params_dict:
            self.set_geometrical_parameters(**params_dict['geometrical'])
        if 'physical' in params_dict:
            self.set_physical_parameters(**params_dict['physical'])
    
    def validate_all(self) -> bool:
        """Validate that all required parameters are set"""
        if self.tech_params is None:
            raise ValueError("Technology parameters not set")
        if self.geom_params is None:
            raise ValueError("Geometrical parameters not set")
        if self.phys_params is None:
            raise ValueError("Physical parameters not set")
        return True
    
    def get_summary(self) -> Dict:
        """Get a summary of all parameters"""
        return {
            'technology': self.tech_params.__dict__ if self.tech_params else None,
            'geometrical': self.geom_params.__dict__ if self.geom_params else None,
            'physical': self.phys_params.__dict__ if self.phys_params else None
        }


# Example usage and default parameters
def create_default_parameters() -> ParametersExtractor:
    """Create a parameters extractor with default values"""
    extractor = ParametersExtractor()
    
    # Default technology parameters (45nm process)
    extractor.set_technology_parameters(
        process_technology=45,  # nm
        supply_voltage=1.0,  # V
        threshold_voltage=0.4,  # V
        mobility=400,  # cm²/(V·s)
        oxide_capacitance=1.5e-14,  # F/cm²
        temperature=300  # K
    )
    
    # Default geometrical parameters
    extractor.set_geometrical_parameters(
        min_width=0.045,  # µm
        min_length=0.045,  # µm
        nmos_width=0.18,  # µm (4x minimum)
        pmos_width=0.36,  # µm (8x minimum, typically 2x NMOS)
        length=0.045  # µm
    )
    
    # Default physical parameters
    extractor.set_physical_parameters(
        load_capacitance=1e-15,  # F (1fF)
        wire_capacitance=1e-16,  # F/µm
        leakage_current=1e-12,  # A (1pA per transistor)
        activity_factor=0.5
    )
    
    return extractor


if __name__ == "__main__":
    # Test the parameters extraction
    extractor = create_default_parameters()
    extractor.validate_all()
    print("Parameters extracted successfully!")
    print("\nSummary:")
    import json
    print(json.dumps(extractor.get_summary(), indent=2))
