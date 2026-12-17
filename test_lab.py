import unittest
import numpy as np
from lab import v1


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=1e-9, atol=1e-9)


class ChapterV1(unittest.TestCase):
    def test_experiment(self):
        r = v1()
        check(r['serial'], [2, 2])
        check(r['parallel'], [0, 2])
        check(r['layernorm_shift'], [0, 0])
        check(r['rms_shift'], [3/np.sqrt(5)-np.sqrt(2), 1/np.sqrt(5)])
        check(r['norm_after_projection'], [np.sqrt(2), 0])
        check(r['projection_after_norm'], [1, 0])
        check(r['jacobian_product'], r['central_difference'])


if __name__ == "__main__":
    unittest.main()
