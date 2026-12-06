# -*- coding: utf-8 -*-
"""
Created on Sun Jan 18 11:09:03 2026

@author: ALMASDAR
"""

import numpy as np

x = np.array([0, 1, 1, 0], dtype=np.uint8)

result = np.bitwise_not(x)

print("Original:", x)
print("After bitwise_not:", result)
