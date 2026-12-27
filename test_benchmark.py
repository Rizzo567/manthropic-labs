import unittest
from benchmark import tokens, errors, score

class Metrics(unittest.TestCase):
    def test_accents(self):
        self.assertEqual(tokens("L’acqua, CAFFÈ!"), tokens("l'acqua caffe\u0300"))
    def test_insert_delete_replace(self):
        self.assertEqual(errors([], ["a"]), 1)
        self.assertEqual(errors(["a"], []), 1)
        self.assertEqual(errors(["a"], ["b"]), 1)
    def test_paired(self):
        a = dict(clip='1', model='x', reference='one two', output='one', latency_ms='10')
        b = dict(a, clip='2', reference='one', latency_ms='20')
        self.assertEqual(score([a,b])['x'], (1/3,15,20))
        for bad in ([a,a], [a,b,dict(b,model='y')], [dict(a,latency_ms='nan')]):
            with self.assertRaises(ValueError):
                score(bad)
