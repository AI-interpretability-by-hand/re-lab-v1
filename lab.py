"""V1 · Residual branches and normalization order"""
import json

import numpy as np


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def norm(x, center=False, eps=0.0):
    """Unit-gain normalization, with optional centering."""
    y = x - x.mean() if center else x
    return y / np.sqrt(y @ y / y.size + eps)


def v1():
    """Compare serial and parallel residual writes, then check the RMSNorm Jacobian."""
    x, da = np.array([1., -1.]), np.array([0., 2.])

    def block(a, serial):
        u = x + a
        # TODO z · See README.md for the exercise.
        z = todo("z")
        return u + np.array([z[1], 0.])

    def change(serial):
        return block(da, serial) - block(0 * da, serial)

    y = np.array([2., 0.])
    P, z = np.diag([1., 0.]), np.ones(2)
    eps, t = 1e-5, 1e-6
    s = np.sqrt(x @ x / x.size + eps)
    J = np.eye(2) / s - np.outer(x, x) / (x.size * s**3)
    fd = (norm(x + t*da, eps=eps) - norm(x - t*da, eps=eps)) / (2*t)
    return dict(serial=change(True), parallel=change(False),
                layernorm_shift=norm(x + 2, True) - norm(x, True),
                rms_shift=norm(y + 1) - norm(y),
                norm_after_projection=norm(P @ z), projection_after_norm=P @ norm(z),
                jacobian_product=J @ da, central_difference=fd)


if __name__ == "__main__":
    print(json.dumps(v1(), default=lambda x: x.tolist(), indent=2, allow_nan=False))
