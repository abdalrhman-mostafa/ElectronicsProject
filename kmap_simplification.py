"""
Phase 3: Karnaugh Map Simplification Module
This module implements 3-input K-map simplification for sum of minterms or product of maxterms
"""

from typing import List, Set, Tuple, Dict
from itertools import combinations


class KarnaughMap3:
    """
    Karnaugh Map simplification for 3-variable Boolean functions
    Variables: A, B, C (or can be named differently)
    """
    
    def __init__(self, var_names: List[str] = None):
        """
        Initialize K-map with variable names
        Args:
            var_names: List of 3 variable names (default: ['A', 'B', 'C'])
        """
        self.var_names = var_names if var_names else ['A', 'B', 'C']
        if len(self.var_names) != 3:
            raise ValueError("K-map must have exactly 3 variables")
        
        # K-map layout (Gray code ordering for BC):
        # A\BC  00  01  11  10
        #  0  | m0  m1  m3  m2
        #  1  | m4  m5  m7  m6
        
        self.kmap_positions = {
            0: (0, 0),  # 000
            1: (0, 1),  # 001
            2: (0, 3),  # 010
            3: (0, 2),  # 011
            4: (1, 0),  # 100
            5: (1, 1),  # 101
            6: (1, 3),  # 110
            7: (1, 2),  # 111
        }
        
    def minterms_to_binary(self, minterm: int) -> str:
        """Convert minterm number to binary string"""
        return format(minterm, '03b')
    
    def binary_to_term(self, binary: str, complement: bool = False) -> str:
        """
        Convert binary string to Boolean term
        Args:
            binary: Binary string (e.g., '101')
            complement: If True, convert 0->var, 1->var' (for maxterms)
        Returns:
            Boolean term (e.g., "A·B'·C")
        """
        term = []
        for i, bit in enumerate(binary):
            if complement:
                # For maxterms: 0 -> var, 1 -> var'
                if bit == '0':
                    term.append(self.var_names[i])
                else:
                    term.append(self.var_names[i] + "'")
            else:
                # For minterms: 1 -> var, 0 -> var'
                if bit == '1':
                    term.append(self.var_names[i])
                else:
                    term.append(self.var_names[i] + "'")
        return '·'.join(term)
    
    def get_adjacent_groups(self, minterms: List[int]) -> List[Set[int]]:
        """
        Find all possible groups of adjacent cells (1s, 2s, 4s, or 8s)
        Returns list of groups sorted by size (largest first)
        """
        minterm_set = set(minterms)
        all_groups = []
        
        # Groups of 8 (all minterms) - constant 1
        if len(minterm_set) == 8:
            all_groups.append(minterm_set)
            return all_groups
        
        # Groups of 4
        four_groups = [
            {0, 1, 2, 3},  # A' (top row)
            {4, 5, 6, 7},  # A (bottom row)
            {0, 1, 4, 5},  # C' (left two columns)
            {2, 3, 6, 7},  # C (right two columns)
            {0, 2, 4, 6},  # B' (columns 00 and 10)
            {1, 3, 5, 7},  # B (columns 01 and 11)
        ]
        
        for group in four_groups:
            if group.issubset(minterm_set):
                all_groups.append(group)
        
        # Groups of 2
        two_groups = [
            # Horizontal pairs
            {0, 1}, {1, 3}, {3, 2}, {2, 0},  # Top row
            {4, 5}, {5, 7}, {7, 6}, {6, 4},  # Bottom row
            # Vertical pairs
            {0, 4}, {1, 5}, {2, 6}, {3, 7},
        ]
        
        for group in two_groups:
            if group.issubset(minterm_set):
                all_groups.append(group)
        
        # Groups of 1 (individual minterms)
        for minterm in minterm_set:
            all_groups.append({minterm})
        
        return all_groups
    
    def group_to_term(self, group: Set[int]) -> str:
        """
        Convert a group of minterms to a product term
        """
        if len(group) == 8:
            return "1"  # All minterms -> constant 1
        
        # Find which variables are constant in the group
        group_list = list(group)
        binary_strings = [self.minterms_to_binary(m) for m in group_list]
        
        term_parts = []
        for i in range(3):
            bits = [b[i] for b in binary_strings]
            if all(bit == '1' for bit in bits):
                term_parts.append(self.var_names[i])
            elif all(bit == '0' for bit in bits):
                term_parts.append(self.var_names[i] + "'")
            # If bits differ, variable is eliminated
        
        if not term_parts:
            return "1"
        return '·'.join(term_parts)
    
    def minimize_sum_of_minterms(self, minterms: List[int]) -> Dict:
        """
        Minimize Boolean function given as sum of minterms
        Args:
            minterms: List of minterm numbers (0-7)
        Returns:
            Dictionary with minimized expression and details
        """
        if not minterms:
            return {
                'minterms': [],
                'expression': '0',
                'prime_implicants': [],
                'num_terms': 0,
                'num_literals': 0
            }
        
        minterms = sorted(set(minterms))
        
        # Validate minterms
        for m in minterms:
            if m < 0 or m > 7:
                raise ValueError(f"Minterm {m} out of range [0-7]")
        
        # Get all possible groups
        all_groups = self.get_adjacent_groups(minterms)
        
        # Use greedy approach to find minimal cover
        uncovered = set(minterms)
        prime_implicants = []
        
        # Sort groups by size (largest first) for greedy selection
        all_groups.sort(key=lambda g: len(g), reverse=True)
        
        for group in all_groups:
            if group & uncovered:  # If group covers any uncovered minterm
                prime_implicants.append(group)
                uncovered -= group
                if not uncovered:
                    break
        
        # Convert groups to terms
        terms = [self.group_to_term(group) for group in prime_implicants]
        
        # Build expression
        if not terms:
            expression = '0'
        elif '1' in terms:
            expression = '1'
        else:
            expression = ' + '.join(terms)
        
        # Count literals
        num_literals = sum(len([c for c in term if c in self.var_names]) for term in terms)
        
        return {
            'minterms': minterms,
            'expression': expression,
            'prime_implicants': [self.group_to_term(g) for g in prime_implicants],
            'num_terms': len(prime_implicants),
            'num_literals': num_literals,
            'groups': prime_implicants
        }
    
    def minimize_product_of_maxterms(self, maxterms: List[int]) -> Dict:
        """
        Minimize Boolean function given as product of maxterms
        Args:
            maxterms: List of maxterm numbers (0-7)
        Returns:
            Dictionary with minimized expression and details
        """
        # Convert maxterms to minterms (complement)
        all_terms = set(range(8))
        maxterm_set = set(maxterms)
        minterms = list(all_terms - maxterm_set)
        
        # Minimize using sum of minterms
        result = self.minimize_sum_of_minterms(minterms)
        
        # Update the result to show it came from maxterms
        result['maxterms'] = sorted(maxterms)
        result['original_type'] = 'product_of_maxterms'
        
        return result
    
    def get_sop_implementation(self, minterms: List[int]) -> Dict:
        """
        Get Sum of Products (SOP) implementation details
        Returns gate-level implementation information
        """
        minimized = self.minimize_sum_of_minterms(minterms)
        
        if minimized['expression'] == '0':
            return {
                'type': 'SOP',
                'expression': '0',
                'gates': [],
                'total_gates': 0,
                'levels': 0
            }
        
        if minimized['expression'] == '1':
            return {
                'type': 'SOP',
                'expression': '1',
                'gates': [],
                'total_gates': 0,
                'levels': 0
            }
        
        terms = minimized['prime_implicants']
        gates = []
        
        # Count NOT gates (for complemented variables)
        not_gates = set()
        for term in terms:
            for var in self.var_names:
                if var + "'" in term:
                    not_gates.add(var)
        
        for var in not_gates:
            gates.append({'type': 'NOT', 'inputs': 1, 'input_vars': [var]})
        
        # AND gates for each product term (if term has more than 1 literal)
        for i, term in enumerate(terms):
            literals = [part.strip() for part in term.split('·')]
            if len(literals) > 1:
                gates.append({'type': 'AND', 'inputs': len(literals), 'term': term})
            elif len(literals) == 1:
                # Single literal, no AND gate needed
                pass
        
        # OR gate to combine all terms (if more than 1 term)
        if len(terms) > 1:
            gates.append({'type': 'OR', 'inputs': len(terms), 'combines': 'all_terms'})
        
        return {
            'type': 'SOP',
            'expression': minimized['expression'],
            'gates': gates,
            'not_gates': len(not_gates),
            'and_gates': sum(1 for g in gates if g['type'] == 'AND'),
            'or_gates': sum(1 for g in gates if g['type'] == 'OR'),
            'total_gates': len(gates),
            'levels': 2 if len(terms) > 1 else 1  # 2-level logic (AND-OR)
        }


if __name__ == "__main__":
    # Test K-map simplification
    kmap = KarnaughMap3(['A', 'B', 'C'])
    
    print("=== Karnaugh Map Simplification Tests ===\n")
    
    # Test 1: Sum of minterms
    print("Test 1: Sum of Minterms Σ(1, 3, 5, 7)")
    minterms1 = [1, 3, 5, 7]
    result1 = kmap.minimize_sum_of_minterms(minterms1)
    print(f"Minterms: {result1['minterms']}")
    print(f"Minimized Expression: {result1['expression']}")
    print(f"Prime Implicants: {result1['prime_implicants']}")
    print(f"Number of terms: {result1['num_terms']}")
    print(f"Number of literals: {result1['num_literals']}")
    print()
    
    # Test 2: Another sum of minterms
    print("Test 2: Sum of Minterms Σ(0, 2, 5, 7)")
    minterms2 = [0, 2, 5, 7]
    result2 = kmap.minimize_sum_of_minterms(minterms2)
    print(f"Minterms: {result2['minterms']}")
    print(f"Minimized Expression: {result2['expression']}")
    print(f"Prime Implicants: {result2['prime_implicants']}")
    print()
    
    # Test 3: Product of maxterms
    print("Test 3: Product of Maxterms Π(0, 2, 4, 6)")
    maxterms3 = [0, 2, 4, 6]
    result3 = kmap.minimize_product_of_maxterms(maxterms3)
    print(f"Maxterms: {result3['maxterms']}")
    print(f"Minimized Expression: {result3['expression']}")
    print(f"Prime Implicants: {result3['prime_implicants']}")
    print()
    
    # Test 4: SOP Implementation
    print("Test 4: SOP Implementation for Σ(1, 2, 3, 5, 7)")
    minterms4 = [1, 2, 3, 5, 7]
    result4 = kmap.minimize_sum_of_minterms(minterms4)
    impl4 = kmap.get_sop_implementation(minterms4)
    print(f"Expression: {result4['expression']}")
    print(f"Gate Implementation:")
    print(f"  NOT gates: {impl4['not_gates']}")
    print(f"  AND gates: {impl4['and_gates']}")
    print(f"  OR gates: {impl4['or_gates']}")
    print(f"  Total gates: {impl4['total_gates']}")
    print(f"  Logic levels: {impl4['levels']}")
