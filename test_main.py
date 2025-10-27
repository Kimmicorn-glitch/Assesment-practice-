import unittest
from main import count_upper_lower, square_elements, flatten_list, is_prime, prime_factors, factorial, fibonacci_series


class TestAllFunctions(unittest.TestCase):

    # ------------------ count_upper_lower ------------------
    def test_count_upper_lower_regular(self):
        self.assertEqual(count_upper_lower("Hello World"), {'upper': 2, 'lower': 8})
        self.assertEqual(count_upper_lower("Python3.9"), {'upper': 1, 'lower': 5})

    def test_count_upper_lower_edge(self):
        self.assertEqual(count_upper_lower(""), {'upper': 0, 'lower': 0})
        self.assertEqual(count_upper_lower("12345"), {'upper': 0, 'lower': 0})
        self.assertEqual(count_upper_lower("ALLUPPER"), {'upper': 8, 'lower': 0})
        self.assertEqual(count_upper_lower("alllower"), {'upper': 0, 'lower': 8})

    # ------------------ square_elements ------------------
    def test_square_elements_regular(self):
        self.assertEqual(square_elements([1, 2, 3, 4]), [1, 4, 9, 16])
        self.assertEqual(square_elements([0, -2, 5]), [0, 4, 25])

    def test_square_elements_edge(self):
        self.assertEqual(square_elements([]), [])
        self.assertEqual(square_elements([1000]), [1000000])
        self.assertEqual(square_elements([-1]), [1])

    # ------------------ flatten_list ------------------
    def test_flatten_list_regular(self):
        self.assertEqual(flatten_list([1, [2, 3, [4, 5]], 6]), [1, 2, 3, 4, 5, 6])
        self.assertEqual(flatten_list([[1, 2], [3, [4]], 5]), [1, 2, 3, 4, 5])

    def test_flatten_list_edge(self):
        self.assertEqual(flatten_list([]), [])
        self.assertEqual(flatten_list([[[[]]]]), [])
        self.assertEqual(flatten_list([1]), [1])
        self.assertEqual(flatten_list([[[1], 2], 3]), [1, 2, 3])

    # ------------------ is_prime ------------------
    def test_is_prime_regular(self):
        self.assertTrue(is_prime(7))
        self.assertFalse(is_prime(10))

    def test_is_prime_edge(self):
        self.assertTrue(is_prime(2))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(-7))

    # ------------------ prime_factors ------------------
    def test_prime_factors_regular(self):
        self.assertEqual(prime_factors(84), [2, 2, 3, 7])
        self.assertEqual(prime_factors(13), [13])
        self.assertEqual(prime_factors(60), [2, 2, 3, 5])

    def test_prime_factors_edge(self):
        self.assertEqual(prime_factors(1), [])
        self.assertEqual(prime_factors(2), [2])
        self.assertEqual(prime_factors(0), [])

    # ------------------ factorial ------------------
    def test_factorial_regular(self):
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)

    def test_factorial_edge(self):
        with self.assertRaises(ValueError):
            factorial(-1)
        with self.assertRaises(ValueError):
            factorial(-100)

    # ------------------ fibonacci_series ------------------
    def test_fibonacci_series_regular(self):
        self.assertEqual(fibonacci_series(10), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])
        self.assertEqual(fibonacci_series(5), [0, 1, 1, 2, 3])

    def test_fibonacci_series_edge(self):
        self.assertEqual(fibonacci_series(0), [])
        self.assertEqual(fibonacci_series(1), [0])
        self.assertEqual(fibonacci_series(2), [0, 1])


if __name__ == "__main__":
    unittest.main()
