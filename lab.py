"""12 · From a single direction to a refusal cone"""
import json
import math


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def add(a, b, scale=1.):
    return [x + scale*y for x, y in zip(a, b, strict=True)]


def unit(v):
    length = math.sqrt(dot(v, v))
    if length <= 1e-12:
        raise ValueError("A direction needs nonzero length")
    return [x/length for x in v]


def erase(v, r):
    """Subtract the orthogonal projection along unit vector r."""
    return add(v, r, -dot(v, r))


def lab12(rng):
    """Measure directions, subspace angles, and nonlinear cross-effects."""
    directions = [unit([a, 1-a, 0]) for a in [.5, .75, 1]]
    # With first basis vector shared, only the second axis tilts.
    # TODO angle · See README.md for the exercise.
    angle = todo("angle")
    def downstream(h):
        x, y, z = h
        return [x, y+x*x, z]
    h = [2, 1, 0]
    return dict(gains=[dot(r, [1, 1, 0]) for r in directions],
                angles=[0, angle], before=downstream(h)[1],
                after=downstream(erase(h, [1, 0, 0]))[1])


if __name__ == "__main__":
    result = lab12(None)
    print(json.dumps(result, indent=2, allow_nan=False))
