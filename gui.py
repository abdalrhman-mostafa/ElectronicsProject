"""
GUI Application for Electronics Project
Provides user interface for inputting parameters and viewing results
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import json
from typing import List

from parameters import ParametersExtractor
from circuit_optimizer import CircuitOptimizer


class ElectronicsProjectGUI:
    """Main GUI application"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Circuit Optimizer - Electronics Project")
        self.root.geometry("1200x800")
        
        # Initialize parameter extractor
        self.param_extractor = ParametersExtractor()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_parameters_tab()
        self.create_logic_function_tab()
        self.create_results_tab()
        
        # Status bar
        self.status_bar = tk.Label(root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def create_parameters_tab(self):
        """Create parameters input tab"""
        params_frame = ttk.Frame(self.notebook)
        self.notebook.add(params_frame, text="Parameters")
        
        # Create canvas with scrollbar
        canvas = tk.Canvas(params_frame)
        scrollbar = ttk.Scrollbar(params_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Technology Parameters
        tech_frame = ttk.LabelFrame(scrollable_frame, text="Technology Parameters", padding=10)
        tech_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        self.tech_entries = {}
        tech_params = [
            ("Process Technology (nm)", "process_technology", "45"),
            ("Supply Voltage (V)", "supply_voltage", "1.0"),
            ("Threshold Voltage (V)", "threshold_voltage", "0.4"),
            ("Mobility (cm²/V·s)", "mobility", "400"),
            ("Oxide Capacitance (F/cm²)", "oxide_capacitance", "1.5e-14"),
            ("Temperature (K)", "temperature", "300"),
        ]
        
        for i, (label, key, default) in enumerate(tech_params):
            tk.Label(tech_frame, text=label).grid(row=i, column=0, sticky="w", pady=5)
            entry = tk.Entry(tech_frame, width=20)
            entry.insert(0, default)
            entry.grid(row=i, column=1, padx=10, pady=5)
            self.tech_entries[key] = entry
        
        # Geometrical Parameters
        geom_frame = ttk.LabelFrame(scrollable_frame, text="Geometrical Parameters", padding=10)
        geom_frame.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
        
        self.geom_entries = {}
        geom_params = [
            ("Minimum Width (µm)", "min_width", "0.045"),
            ("Minimum Length (µm)", "min_length", "0.045"),
            ("NMOS Width (µm)", "nmos_width", "0.18"),
            ("PMOS Width (µm)", "pmos_width", "0.36"),
            ("Channel Length (µm)", "length", "0.045"),
        ]
        
        for i, (label, key, default) in enumerate(geom_params):
            tk.Label(geom_frame, text=label).grid(row=i, column=0, sticky="w", pady=5)
            entry = tk.Entry(geom_frame, width=20)
            entry.insert(0, default)
            entry.grid(row=i, column=1, padx=10, pady=5)
            self.geom_entries[key] = entry
        
        # Physical Parameters
        phys_frame = ttk.LabelFrame(scrollable_frame, text="Physical Parameters", padding=10)
        phys_frame.grid(row=2, column=0, padx=10, pady=10, sticky="ew")
        
        self.phys_entries = {}
        phys_params = [
            ("Load Capacitance (F)", "load_capacitance", "1e-15"),
            ("Wire Capacitance (F/µm)", "wire_capacitance", "1e-16"),
            ("Leakage Current (A)", "leakage_current", "1e-12"),
            ("Activity Factor (0-1)", "activity_factor", "0.5"),
        ]
        
        for i, (label, key, default) in enumerate(phys_params):
            tk.Label(phys_frame, text=label).grid(row=i, column=0, sticky="w", pady=5)
            entry = tk.Entry(phys_frame, width=20)
            entry.insert(0, default)
            entry.grid(row=i, column=1, padx=10, pady=5)
            self.phys_entries[key] = entry
        
        # Buttons
        button_frame = ttk.Frame(scrollable_frame)
        button_frame.grid(row=3, column=0, pady=20)
        
        ttk.Button(button_frame, text="Load Default Parameters", 
                  command=self.load_default_params).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Validate Parameters", 
                  command=self.validate_params).pack(side=tk.LEFT, padx=5)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def create_logic_function_tab(self):
        """Create logic function input tab"""
        logic_frame = ttk.Frame(self.notebook)
        self.notebook.add(logic_frame, text="Logic Function")
        
        # Instructions
        instr_frame = ttk.LabelFrame(logic_frame, text="Instructions", padding=10)
        instr_frame.pack(fill='x', padx=10, pady=10)
        
        instructions = """
        Enter the logic function as Sum of Minterms or Product of Maxterms.
        
        For 3-input function (A, B, C):
        - Minterms are numbered 0-7 (corresponding to binary 000-111)
        - Example: Σ(1,3,5,7) represents minterms 1, 3, 5, and 7
        
        Enter minterms as comma-separated numbers: 1,3,5,7
        """
        
        tk.Label(instr_frame, text=instructions, justify=tk.LEFT).pack()
        
        # Input frame
        input_frame = ttk.LabelFrame(logic_frame, text="Logic Function Input", padding=10)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        # Variable names
        tk.Label(input_frame, text="Variable Names (3 variables):").grid(row=0, column=0, sticky="w", pady=5)
        self.var_names_entry = tk.Entry(input_frame, width=30)
        self.var_names_entry.insert(0, "A,B,C")
        self.var_names_entry.grid(row=0, column=1, padx=10, pady=5)
        
        # Function type
        tk.Label(input_frame, text="Function Type:").grid(row=1, column=0, sticky="w", pady=5)
        self.func_type_var = tk.StringVar(value="minterms")
        ttk.Radiobutton(input_frame, text="Sum of Minterms", variable=self.func_type_var, 
                       value="minterms").grid(row=1, column=1, sticky="w", padx=10)
        ttk.Radiobutton(input_frame, text="Product of Maxterms", variable=self.func_type_var, 
                       value="maxterms").grid(row=2, column=1, sticky="w", padx=10)
        
        # Terms input
        tk.Label(input_frame, text="Enter Terms (comma-separated):").grid(row=3, column=0, sticky="w", pady=5)
        self.terms_entry = tk.Entry(input_frame, width=30)
        self.terms_entry.insert(0, "1,3,5,7")
        self.terms_entry.grid(row=3, column=1, padx=10, pady=5)
        
        # Operating frequency
        tk.Label(input_frame, text="Operating Frequency (Hz):").grid(row=4, column=0, sticky="w", pady=5)
        self.freq_entry = tk.Entry(input_frame, width=30)
        self.freq_entry.insert(0, "1e9")
        self.freq_entry.grid(row=4, column=1, padx=10, pady=5)
        tk.Label(input_frame, text="(e.g., 1e9 for 1 GHz)").grid(row=4, column=2, sticky="w")
        
        # Calculate button
        calc_frame = ttk.Frame(logic_frame)
        calc_frame.pack(pady=20)
        
        ttk.Button(calc_frame, text="Calculate Circuit", 
                  command=self.calculate_circuit, 
                  style='Accent.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(calc_frame, text="Optimize for Area", 
                  command=lambda: self.optimize_circuit('area')).pack(side=tk.LEFT, padx=5)
        ttk.Button(calc_frame, text="Optimize for Power", 
                  command=lambda: self.optimize_circuit('power')).pack(side=tk.LEFT, padx=5)
        ttk.Button(calc_frame, text="Optimize for Speed", 
                  command=lambda: self.optimize_circuit('speed')).pack(side=tk.LEFT, padx=5)
    
    def create_results_tab(self):
        """Create results display tab"""
        results_frame = ttk.Frame(self.notebook)
        self.notebook.add(results_frame, text="Results")
        
        # Results text area
        self.results_text = scrolledtext.ScrolledText(results_frame, wrap=tk.WORD, 
                                                      width=100, height=40, font=('Courier', 10))
        self.results_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Buttons
        button_frame = ttk.Frame(results_frame)
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text="Clear Results", 
                  command=self.clear_results).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Export Results", 
                  command=self.export_results).pack(side=tk.LEFT, padx=5)
    
    def load_default_params(self):
        """Load default parameters"""
        from parameters import create_default_parameters
        self.param_extractor = create_default_parameters()
        
        # Update GUI
        tech = self.param_extractor.tech_params
        self.tech_entries['process_technology'].delete(0, tk.END)
        self.tech_entries['process_technology'].insert(0, str(tech.process_technology))
        self.tech_entries['supply_voltage'].delete(0, tk.END)
        self.tech_entries['supply_voltage'].insert(0, str(tech.supply_voltage))
        self.tech_entries['threshold_voltage'].delete(0, tk.END)
        self.tech_entries['threshold_voltage'].insert(0, str(tech.threshold_voltage))
        self.tech_entries['mobility'].delete(0, tk.END)
        self.tech_entries['mobility'].insert(0, str(tech.mobility))
        self.tech_entries['oxide_capacitance'].delete(0, tk.END)
        self.tech_entries['oxide_capacitance'].insert(0, str(tech.oxide_capacitance))
        self.tech_entries['temperature'].delete(0, tk.END)
        self.tech_entries['temperature'].insert(0, str(tech.temperature))
        
        messagebox.showinfo("Success", "Default parameters loaded successfully!")
        self.status_bar.config(text="Default parameters loaded")
    
    def validate_params(self):
        """Validate input parameters"""
        try:
            # Extract parameters
            tech_params = {key: float(entry.get()) for key, entry in self.tech_entries.items()}
            geom_params = {key: float(entry.get()) for key, entry in self.geom_entries.items()}
            phys_params = {key: float(entry.get()) for key, entry in self.phys_entries.items()}
            
            # Set parameters
            self.param_extractor.set_technology_parameters(**tech_params)
            self.param_extractor.set_geometrical_parameters(**geom_params)
            self.param_extractor.set_physical_parameters(**phys_params)
            
            # Validate
            self.param_extractor.validate_all()
            
            messagebox.showinfo("Success", "All parameters are valid!")
            self.status_bar.config(text="Parameters validated successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Parameter validation failed:\n{str(e)}")
            self.status_bar.config(text="Parameter validation failed")
    
    def get_minterms(self) -> List[int]:
        """Get minterms from input"""
        terms_str = self.terms_entry.get().strip()
        terms = [int(t.strip()) for t in terms_str.split(',')]
        
        func_type = self.func_type_var.get()
        if func_type == "maxterms":
            # Convert maxterms to minterms
            all_terms = set(range(8))
            terms = list(all_terms - set(terms))
        
        return terms
    
    def calculate_circuit(self):
        """Calculate circuit implementation"""
        try:
            # Validate parameters first
            tech_params = {key: float(entry.get()) for key, entry in self.tech_entries.items()}
            geom_params = {key: float(entry.get()) for key, entry in self.geom_entries.items()}
            phys_params = {key: float(entry.get()) for key, entry in self.phys_entries.items()}
            
            self.param_extractor.set_technology_parameters(**tech_params)
            self.param_extractor.set_geometrical_parameters(**geom_params)
            self.param_extractor.set_physical_parameters(**phys_params)
            self.param_extractor.validate_all()
            
            # Get logic function
            minterms = self.get_minterms()
            var_names = [v.strip() for v in self.var_names_entry.get().split(',')]
            frequency = float(eval(self.freq_entry.get()))
            
            # Create optimizer
            optimizer = CircuitOptimizer(
                self.param_extractor.tech_params,
                self.param_extractor.geom_params,
                self.param_extractor.phys_params
            )
            
            # Calculate implementation
            result = optimizer.calculate_circuit_implementation(minterms, var_names, frequency)
            
            # Display results
            self.display_results(result, "Circuit Implementation")
            self.status_bar.config(text="Circuit calculated successfully")
            
        except Exception as e:
            messagebox.showerror("Error", f"Calculation failed:\n{str(e)}")
            self.status_bar.config(text="Calculation failed")
    
    def optimize_circuit(self, optimization_type: str):
        """Optimize circuit for area, power, or speed"""
        try:
            # Validate parameters
            tech_params = {key: float(entry.get()) for key, entry in self.tech_entries.items()}
            geom_params = {key: float(entry.get()) for key, entry in self.geom_entries.items()}
            phys_params = {key: float(entry.get()) for key, entry in self.phys_entries.items()}
            
            self.param_extractor.set_technology_parameters(**tech_params)
            self.param_extractor.set_geometrical_parameters(**geom_params)
            self.param_extractor.set_physical_parameters(**phys_params)
            self.param_extractor.validate_all()
            
            # Get logic function
            minterms = self.get_minterms()
            
            # Create optimizer
            optimizer = CircuitOptimizer(
                self.param_extractor.tech_params,
                self.param_extractor.geom_params,
                self.param_extractor.phys_params
            )
            
            # Optimize
            if optimization_type == 'area':
                result = optimizer.optimize_for_area(minterms)
                title = "Area Optimization"
            elif optimization_type == 'power':
                result = optimizer.optimize_for_power(minterms)
                title = "Power Optimization"
            elif optimization_type == 'speed':
                result = optimizer.optimize_for_speed(minterms)
                title = "Speed Optimization"
            
            # Display results
            self.display_results(result, title)
            self.status_bar.config(text=f"{title} completed successfully")
            
        except Exception as e:
            messagebox.showerror("Error", f"Optimization failed:\n{str(e)}")
            self.status_bar.config(text="Optimization failed")
    
    def display_results(self, result: dict, title: str):
        """Display results in the results tab"""
        self.results_text.delete(1.0, tk.END)
        
        # Format results
        output = f"{'=' * 80}\n"
        output += f"{title.center(80)}\n"
        output += f"{'=' * 80}\n\n"
        
        output += json.dumps(result, indent=2, default=str)
        output += "\n\n"
        
        # Add formatted summary
        if 'minimized_expression' in result:
            output += f"\n{'=' * 80}\n"
            output += "SUMMARY\n"
            output += f"{'=' * 80}\n\n"
            
            if 'implementation' in result:
                impl = result['implementation']
            else:
                impl = result
            
            output += f"Minimized Expression: {impl.get('minimized_expression', 'N/A')}\n"
            output += f"Prime Implicants: {impl.get('prime_implicants', 'N/A')}\n\n"
            
            output += f"Total Area: {impl.get('total_area_um2', 0):.6f} µm²\n"
            output += f"Total Power: {impl.get('total_power_mW', 0):.6f} mW\n"
            output += f"Critical Path Delay: {impl.get('critical_path_delay_ns', 0):.3f} ns\n"
            output += f"Maximum Bit Rate: {impl.get('max_bit_rate_Mbps', 0):.3f} Mbps ({impl.get('max_bit_rate_Gbps', 0):.6f} Gbps)\n\n"
            
            output += f"Total Gates: {impl.get('total_gates', 0)}\n"
            output += f"Gate Breakdown: {impl.get('gates_breakdown', {})}\n"
        
        self.results_text.insert(1.0, output)
        
        # Switch to results tab
        self.notebook.select(2)
    
    def clear_results(self):
        """Clear results display"""
        self.results_text.delete(1.0, tk.END)
        self.status_bar.config(text="Results cleared")
    
    def export_results(self):
        """Export results to file"""
        from tkinter import filedialog
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w') as f:
                    f.write(self.results_text.get(1.0, tk.END))
                messagebox.showinfo("Success", f"Results exported to {filename}")
                self.status_bar.config(text=f"Results exported to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Export failed:\n{str(e)}")


def main():
    """Main function to run the GUI"""
    root = tk.Tk()
    app = ElectronicsProjectGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
