from unittest import TestCase
from helpers.utils import find_in_matrix, matrix,flatten

class TestUtils(TestCase):
    
    def test_matrix(self):
        self.assertListEqual(matrix([1,2,3,4,5,6,7,8,9],3),[[1, 2, 3], [4,5,6], [7,8,9]])
        
    def test_flatten(self):
        self.assertListEqual(flatten([[1, 2, 3], [4,5,6], [7,8,9]]),[1,2,3,4,5,6,7,8,9])
        
    def test_find_in_matrix(self):
        self.assertEqual(find_in_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]],5),(1,1))
        self.assertEqual(find_in_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]],10),None)
    