import unittest

# =====================================================================
# 1. YOUR APPLICATION CODE
# =====================================================================
def add_numbers(a, b):
    return a + b


# =====================================================================
# 2. YOUR AUTOMATED TESTS
# =====================================================================
class TestApplication(unittest.TestCase):
    
    def test_add_positive_numbers(self):
        self.assertEqual(add_numbers(10, 5), 15)

    def test_add_negative_numbers(self):
        self.assertEqual(add_numbers(-1, -1), -2)


# This triggers the tests when the file is run directly
if __name__ == "__main__":
    unittest.main()