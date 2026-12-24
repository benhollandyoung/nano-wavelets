""" Staircase test"""
import numpy as np
from nano_wavelets.denoise import denoise
from nano_wavelets.segment import segment

def test_staircase_jumps_survive():
    rng = np.random.default_rng(0)
    x = np.repeat([0.0, 3.0, -2.0, 1.0], 300) + rng.normal(0, 0.3, 1200)
    levels = segment(denoise(x))
    found = [lev.start for lev in levels][1:]
    for true_jump in [300, 600, 900]:
        assert any(abs(f - true_jump) <= 10 for f in found)
