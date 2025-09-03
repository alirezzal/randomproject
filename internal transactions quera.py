import numpy as np
import sys

"""
settling debt between 3 companies
Input: A matrix where matrix[i][j] represents the amount company i owes to company j.(multi rowed input)
output: A matrix that shows optimal way how much each company should pay the others
"""
def calculate_net_positions(matrix):
    n = len(matrix)
    nets = [0] * n
    for i in range(n):
        # Amount owed to company i (column i)
        credit = sum(matrix[j][i] for j in range(n))
        # Amount company i owes to others (row i)
        debit = sum(matrix[i][j] for j in range(n))
        nets[i] = credit - debit
    return nets

def minimize_transactions(matrix):
    nets = calculate_net_positions(matrix)
    n = len(nets)
    
    # Create a settlement matrix (initially all zeros)
    settlement = np.zeros((n, n), dtype=int)
    
    # Separate into creditors (positive) and debtors (negative)
    creditors = []
    debtors = []
    for i, net in enumerate(nets):
        if net > 0:
            creditors.append((i, net))
        elif net < 0:
            debtors.append((i, -net))
            
    # Sort by amount (largest first)
    creditors.sort(key=lambda x: x[1], reverse=True)
    debtors.sort(key=lambda x: x[1], reverse=True)
    
    # Process transactions
    c_idx = 0
    d_idx = 0
    while c_idx < len(creditors) and d_idx < len(debtors):
        cred_comp, cred_amt = creditors[c_idx]
        deb_comp, deb_amt = debtors[d_idx]
        
        amount = min(cred_amt, deb_amt)
        
        # Record the transaction in the settlement matrix
        settlement[deb_comp][cred_comp] = amount
        
        # Update the amounts
        creditors[c_idx] = (cred_comp, cred_amt - amount)
        debtors[d_idx] = (deb_comp, deb_amt - amount)
        
        # Move to next creditor or debtor if settled
        if creditors[c_idx][1] == 0:
            c_idx += 1
        if debtors[d_idx][1] == 0:
            d_idx += 1
            
    return settlement

def main():
    # Read from standard input
    input_lines = sys.stdin.read().splitlines()
    matrix = np.array([list(map(int, line.split())) for line in input_lines])

    # Calculate settlement matrix
    settlement_matrix = minimize_transactions(matrix)
    
    #show settlement
    print(settlement_matrix)

if __name__ == "__main__":
    main()