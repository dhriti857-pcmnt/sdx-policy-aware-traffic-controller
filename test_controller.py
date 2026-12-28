import unittest
from controller import shortest_path, compile_policy

class Tests(unittest.TestCase):
    def setUp(self):
        self.g={'A':['B','C'],'B':['A','D'],'C':['A','D'],'D':['B','C']}
    def test_shortest(self):
        self.assertEqual(shortest_path(self.g,'A','D'),['A','B','D'])
    def test_failure(self):
        self.assertEqual(shortest_path(self.g,'A','D',{frozenset(('B','D'))}),['A','C','D'])
    def test_block(self):
        self.assertEqual(compile_policy(dict(source='A',destination='D',protocol='UDP',action='block'),self.g)['action'],'drop')
    def test_redirect(self):
        p=dict(source='A',destination='D',protocol='TCP',action='redirect',via='C')
        self.assertEqual(compile_policy(p,self.g)['path'],['A','C','D'])
    def test_unreachable(self):
        self.assertIsNone(shortest_path(self.g,'A','D',{frozenset(('B','D')),frozenset(('C','D'))}))
    def test_invalid(self):
        with self.assertRaises(ValueError):
            compile_policy(dict(source='X',destination='D',protocol='TCP',action='allow'),self.g)
if __name__=='__main__':
    unittest.main()
