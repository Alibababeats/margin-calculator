"""
Ali Salem
Business calculator for marginal cost using derivitaves
"""

import sympy as sy #contains a function needed to calculate derivitaves. (acts like a formula/calculator) 

class Margins:
    """
        Complex calculus formula translated into python
    """
    def __init__(self):
        pass
    def find_quantity(self, a, b, c, p): #a b and c are values in the expression. p is the price per unit
        """
        Finds out how many units to sell (optimal quantity) to maximize profit.
        
        Returns:
            str: formatnum: the max quantity rounded to two decimal places 
        """
        print("a is the curve of the cost ")
        print("b is the cost per unit")
        print("c is the fixed costs/expenses to make the item")
        print("p is the price per unit")

        q = sy.symbols('q')

        cost = a*q**2 + b*q + c #cost function

        rev = p * q #revenue function


        mcost = sy.diff(cost, q) #marginal cost(derivative)
        mrev = sy.diff(rev, q) #marginal revenue(derivative)


        answer = sy.solve(mcost - mrev, q) #maximizing profit
        decnum = float(answer[0])
        formatnum = f"{decnum:.2f}" # keeps it to 2 decimal places
        
        
        return print("You would need to sell", formatnum, "units of your item to maximize your profit")

         
    
    
    
def main():
    #example use cases
    margins = Margins()
    margins.find_quantity(2.00, 15.00, 12.00, 30.00)
    margins.find_quantity(0.10, 7.00, 300.00, 20.00 )
    
if __name__ == "__main__":
    main()