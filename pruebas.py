import unittest
from calculator import Calculator
 
class TestsCalculator(unittest.TestCase):
    def test_add_functionality(self):
        calc_add = Calculator(10, 20).calc_add()
        self.assertEqual(calc_add, 30)
 
    def test_add_functionality_two_negative_numbers(self):
        
        calc_add = Calculator(-10, -20).calc_add()
        self.assertEqual(calc_add, -30)
    
    def test_add_functionality_one_positive_one_negative(self):
        calc_add = Calculator(30, -20).calc_add()   
        self.assertEqual(calc_add, 10)
        
    def test_diff_functionality(self):
        calc_diff = Calculator(20, 10).calc_diff()
        self.assertEqual(calc_diff, 10)
        
    def test_diff_functionality_two_negative_numbers(self):
        calc_diff = Calculator(-20, -10).calc_diff()
        self.assertEqual(calc_diff, -10)
    
    def test_diff_functionality_one_positive_one_negative(self):
        calc_diff = Calculator(20, -10).calc_diff()
        self.assertEqual(calc_diff, 30)
        
    def test_prod_functionality(self):
        calc_prod = Calculator(10, 20).calc_prod()
        self.assertEqual(calc_prod, 200)
    
    def test_prod_functionality_two_negative_numbers(self):
        calc_prod = Calculator(-10, -20).calc_prod()
        self.assertEqual(calc_prod, 200)
    
    def test_prod_functionality_one_positive_one_negative(self):
        calc_prod = Calculator(10, -20).calc_prod()
        self.assertEqual(calc_prod, -200)
    
    def test_prod_functionality_zero(self):
        calc_prod = Calculator(0, 20).calc_prod()
        self.assertEqual(calc_prod, 0)
        
        calc_prod = Calculator(10, 0).calc_prod()
        self.assertEqual(calc_prod, 0)
        
        calc_prod = Calculator(0, 0).calc_prod()
        self.assertEqual(calc_prod, 0)
        
        
        
    
        
if __name__ == '__main__':
    unittest.main()
    print("Run tests!")