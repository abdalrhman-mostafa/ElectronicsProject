# Digital Circuit Optimizer - Electronics Project

## Project Overview

This software system accepts technology parameters, geometrical parameters, physical parameters, and a 3-input logic function (as sum of minterms) to calculate:

1. **Optimum Area**
2. **Maximum Power Consumption**
3. **Optimum Maximum Bit Rate**

## Project Structure

The project is divided into 4 phases:

### Phase 1: Parameters Extraction (`parameters.py`)
- Extracts and validates technology parameters (process technology, voltage, mobility, etc.)
- Manages geometrical parameters (transistor widths, lengths)
- Handles physical parameters (capacitances, leakage current)

### Phase 2: Gate Characteristics (`gate_characteristics.py`)
- Calculates Area, Power, and Delay for:
  - NOT gates (Inverters)
  - NAND gates (n inputs)
  - NOR gates (n inputs)
- Uses CMOS transistor models

### Phase 3: K-map Simplification (`kmap_simplification.py`)
- Implements 3-variable Karnaugh Map simplification
- Supports Sum of Minterms (SOP)
- Supports Product of Maxterms (POS)
- Generates optimized Boolean expressions

### Phase 4: Circuit Optimization (`circuit_optimizer.py`)
- Calculates complete circuit implementation
- Determines optimum area, power, and maximum bit rate
- Provides optimization for:
  - Area minimization
  - Power minimization
  - Speed maximization (bit rate)

## Files

- `main.py` - Main application with demonstrations of all phases
- `gui.py` - Graphical user interface application
- `parameters.py` - Phase 1: Parameters extraction
- `gate_characteristics.py` - Phase 2: Gate calculations
- `kmap_simplification.py` - Phase 3: Boolean simplification
- `circuit_optimizer.py` - Phase 4: Circuit optimization
- `README.md` - This file

## Installation

### Requirements
- Python 3.7 or higher
- tkinter (usually included with Python)

### Setup
```bash
# Clone or download the project
cd ElectronicsProject

# No additional packages required - uses Python standard library
```

## Usage

### Command Line Interface
Run the main demonstration:
```bash
python main.py
```

This will run demonstrations of all 4 phases with example calculations.

### Graphical User Interface
Run the GUI application:
```bash
python gui.py
```

The GUI provides:
- **Parameters Tab**: Input technology, geometrical, and physical parameters
- **Logic Function Tab**: Enter 3-input logic function as sum of minterms
- **Results Tab**: View calculated results and optimizations

### Testing Individual Modules

Test each phase separately:

```bash
# Test Phase 1: Parameters Extraction
python parameters.py

# Test Phase 2: Gate Characteristics
python gate_characteristics.py

# Test Phase 3: K-map Simplification
python kmap_simplification.py

# Test Phase 4: Circuit Optimization
python circuit_optimizer.py
```

## Example Usage

### Example 1: Simple Logic Function

```python
from parameters import create_default_parameters
from circuit_optimizer import CircuitOptimizer

# Create parameters
extractor = create_default_parameters()

# Create optimizer
optimizer = CircuitOptimizer(
    extractor.tech_params,
    extractor.geom_params,
    extractor.phys_params
)

# Define logic function: F(A,B,C) = Σ(1,3,5,7) = B
minterms = [1, 3, 5, 7]

# Calculate implementation
result = optimizer.calculate_circuit_implementation(minterms, frequency=1e9)

print(f"Expression: {result['minimized_expression']}")
print(f"Area: {result['total_area_um2']:.6f} µm²")
print(f"Power: {result['total_power_mW']:.6f} mW")
print(f"Max Bit Rate: {result['max_bit_rate_Gbps']:.3f} Gbps")
```

### Example 2: Optimization

```python
# Optimize for area
area_opt = optimizer.optimize_for_area(minterms)
print(f"Minimum Area: {area_opt['optimized_area_um2']:.6f} µm²")

# Optimize for power
power_opt = optimizer.optimize_for_power(minterms)
print(f"Minimum Power: {power_opt['minimized_power_mW']:.6f} mW")

# Optimize for speed
speed_opt = optimizer.optimize_for_speed(minterms)
print(f"Maximum Bit Rate: {speed_opt['max_bit_rate_Gbps']:.3f} Gbps")
```

## Input Parameters

### Technology Parameters
- Process Technology (nm): e.g., 45
- Supply Voltage (V): e.g., 1.0
- Threshold Voltage (V): e.g., 0.4
- Mobility (cm²/V·s): e.g., 400
- Oxide Capacitance (F/cm²): e.g., 1.5e-14
- Temperature (K): e.g., 300

### Geometrical Parameters
- Minimum Width (µm): e.g., 0.045
- Minimum Length (µm): e.g., 0.045
- NMOS Width (µm): e.g., 0.18
- PMOS Width (µm): e.g., 0.36
- Channel Length (µm): e.g., 0.045

### Physical Parameters
- Load Capacitance (F): e.g., 1e-15
- Wire Capacitance (F/µm): e.g., 1e-16
- Leakage Current (A): e.g., 1e-12
- Activity Factor: e.g., 0.5 (range: 0-1)

### Logic Function (3 inputs)
- Variable Names: A, B, C (or custom)
- Function Type: Sum of Minterms or Product of Maxterms
- Terms: Comma-separated numbers 0-7
  - Example: 1,3,5,7 represents Σ(1,3,5,7)

## Output Results

The system calculates and displays:

1. **Minimized Boolean Expression**
   - Prime implicants
   - Number of product terms
   - Number of literals

2. **Circuit Implementation**
   - Gate types and counts (NOT, NAND, NOR)
   - Total gate count
   - Logic levels

3. **Area Analysis**
   - Total circuit area (µm²)
   - Area per gate type

4. **Power Analysis**
   - Total power consumption (mW)
   - Dynamic power
   - Static (leakage) power

5. **Timing Analysis**
   - Critical path delay (ns)
   - Maximum bit rate (Gbps)
   - Operating frequency

## Features

- ✓ Complete 4-phase implementation
- ✓ Accurate CMOS transistor models
- ✓ Karnaugh map simplification (3 inputs)
- ✓ Multiple optimization strategies
- ✓ GUI and CLI interfaces
- ✓ Comprehensive parameter validation
- ✓ Detailed gate-level implementation
- ✓ Support for different operating frequencies

## Technical Details

### CMOS Implementation
- NOT gates: Single inverter
- AND gates: NAND + NOT
- OR gates: NOR + NOT
- Proper transistor sizing for series/parallel configurations

### Delay Model
- RC delay model: td = 0.69 × R × C
- Considers both NMOS and PMOS resistances
- Accounts for load and gate capacitances

### Power Model
- Dynamic power: P_dyn = α × C × Vdd² × f
- Static power: P_static = Vdd × I_leak × N
- Total power = Dynamic + Static

### Area Model
- Transistor area: W × L
- Total circuit area = sum of all transistor areas

## License

Educational project for digital electronics course.

## Author

Electronics Project - Digital Circuit Design and Optimization

## Date

December 2, 2025
