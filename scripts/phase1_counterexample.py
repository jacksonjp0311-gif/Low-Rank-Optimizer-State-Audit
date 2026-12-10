#!/usr/bin/env python3
"""
Phase 1 counterexample verification for APOLLO scaling bound.
n=512, r=256, specific sparse gradient pair for channel 0.
"""

import numpy as np
from numpy.linalg import norm

np.random.seed(42)

n = 512
r = 256
d = 1e-6
beta1 = 0.9
beta2 = 0.999
eps_adam = 1e-6
eps_bound = 0.5
claimed_upper = np.sqrt(1 + eps_bound) / (1 - eps_bound)

print(f"Claimed upper bound: {claimed_upper:.5f}")

# Fixed Gaussian projection P: r x n, entries ~ N(0, 1/r)
P = np.random.normal(0, 1/np.sqrt(r), size=(r, n)).astype(np.float64)

# Construct g1 and g2 for the first channel (column 0)
# g1 = e1 + d * w
# g2 = e1 - beta1 * d * w
# w = (0, 1, ..., 1)
w = np.ones(n)
w[0] = 0.0

g1 = np.zeros(n)
g1[0] = 1.0
g1 += d * w

g2 = np.zeros(n)
g2[0] = 1.0
g2 -= beta1 * d * w

print(f"||g1|| = {norm(g1):.6f}")
print(f"||g2|| = {norm(g2):.6f}")

# Full-space Adam on channel 0 (one step from zero)
# At step 1: m1 = (1-beta1)*g1, v1 = (1-beta2)*g1**2
m1 = (1 - beta1) * g1
v1 = (1 - beta2) * (g1 ** 2)

# At step 2: m2 = beta1*m1 + (1-beta1)*g2
# v2 = beta2*v1 + (1-beta2)*g2**2
m2 = beta1 * m1 + (1 - beta1) * g2
v2 = beta2 * v1 + (1 - beta2) * (g2 ** 2)

# Full-space normalized scale s = ||m2 / (sqrt(v2)+eps)|| / ||g2||
tilde_full = m2 / (np.sqrt(v2) + eps_adam)
s_full = norm(tilde_full) / norm(g2)

print(f"Full-space s = {s_full:.6f}")
print(f"m2 support on coord 0: {m2[0]:.6e}")
print(f"m2 other coords max abs: {np.max(np.abs(m2[1:])):.6e}")

# Projected path
R1 = P @ g1
R2 = P @ g2

# Projected Adam
m1R = (1 - beta1) * R1
v1R = (1 - beta2) * (R1 ** 2)

m2R = beta1 * m1R + (1 - beta1) * R2
v2R = beta2 * v1R + (1 - beta2) * (R2 ** 2)

tilde_R = m2R / (np.sqrt(v2R) + eps_adam)
s_R = norm(tilde_R) / norm(R2)

print(f"Projected s^R = {s_R:.6f}")

# Scale ratio with the √(n/r) factor
scale_factor = np.sqrt(n / r)
ratio = scale_factor * s_R / s_full

print(f"√(n/r) = {scale_factor:.4f}")
print(f"Ratio √(n/r) * s^R / s = {ratio:.5f}")
print(f"Violates upper bound {claimed_upper:.5f}? {ratio > claimed_upper}")

# Also check the raw ratio without the scale factor
raw_ratio = s_R / s_full
print(f"Raw s^R / s = {raw_ratio:.5f}")
