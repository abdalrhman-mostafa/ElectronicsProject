#!/usr/bin/env python3
"""
Quick start script for Electronics Project
"""

import sys
import os

def main():
    print("\n" + "="*80)
    print("Digital Circuit Optimizer - Electronics Project".center(80))
    print("="*80 + "\n")
    
    print("Choose an option:")
    print("1. Run demonstration (all 4 phases)")
    print("2. Launch GUI application")
    print("3. Test individual modules")
    print("4. Exit")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == "1":
        print("\nRunning main demonstration...\n")
        os.system("python main.py")
    elif choice == "2":
        print("\nLaunching GUI application...\n")
        os.system("python gui.py")
    elif choice == "3":
        print("\nAvailable modules:")
        print("1. parameters.py - Phase 1: Parameters Extraction")
        print("2. gate_characteristics.py - Phase 2: Gate Characteristics")
        print("3. kmap_simplification.py - Phase 3: K-map Simplification")
        print("4. circuit_optimizer.py - Phase 4: Circuit Optimization")
        
        module_choice = input("\nEnter module number (1-4): ").strip()
        modules = {
            "1": "parameters.py",
            "2": "gate_characteristics.py",
            "3": "kmap_simplification.py",
            "4": "circuit_optimizer.py"
        }
        
        if module_choice in modules:
            print(f"\nRunning {modules[module_choice]}...\n")
            os.system(f"python {modules[module_choice]}")
        else:
            print("Invalid choice!")
    elif choice == "4":
        print("\nGoodbye!")
        sys.exit(0)
    else:
        print("\nInvalid choice!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Goodbye!")
        sys.exit(0)
