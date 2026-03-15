import numpy as np
from matplotlib import pyplot as plt

"""
Yellow filter
"""
N_Y = np.arange(0, 21)

light_Y = np.array(
    [73, 55.5, 47, 40, 34.9, 29.5, 25.8, 21.8, 18.1, 14.5, 11.5, 7.8, 5, 2, 99.5, 96.6, 94.1, 91.6, 89.3, 87.2, 85]
)
for i in range(len(light_Y)):
    if light_Y[i] > 80:
        light_Y[i] = light_Y[i] - 100

light_Y *= 10
dark_Y = np.array(
    [73, 50.5, 43.3, 36.9, 31.8, 27.2, 23.1, 19.2, 16, 12.4, 9.5, 6, 3.6, 0.3, 98, 95.3, 93, 90.1, 88.3, 86, 83.2]
)
for i in range(len(dark_Y)):
    if dark_Y[i] > 80:
        dark_Y[i] = dark_Y[i] - 100
dark_Y *= 10

"""
Green filter
"""
N_G = np.arange(0, 21)

light_G = np.array(
    [0, 20, 28.4, 35.8, 40.7, 45, 49.6, 53.8, 57, 60.5, 63.7, 66.5, 69.8, 72.2, 74.9, 77.8, 80.1, 82.3, 84.8, 87.2, 89.2]
)
light_G *= 10

dark_G = np.array(
    [0, 24.5, 32.5, 38.1, 43, 47.2, 51.3, 54.7, 58.5, 61.7, 65.2, 68, 71, 73.7, 76.2, 78.2, 81.2, 83.6, 86, 88.5, 90.6]
)
dark_G *= 10

"""
-------------------
Beats
-------------------
"""

"""T1"""

N_T1 = np.arange(0, 15)
light_T1 = np.array(
    [75, 5.9, 3.5, 0.8, 98, 95.4, 93.5, 90.7, 88.8, 86.4, 84, 81.9, 79.7, 77.7, 76.2]
)
light_T1 *= 10

dark_T1 = np.array(
    [75, 7.7, 4.7, 1.8, 99.5, 97, 94.1, 91.8, 89.3, 87.1, 85, 82.9, 80.7, 78.3, 76.6]
)
dark_T1 *= 10

"""T2"""
N_T2 = np.arange(0, 13)
light_T2 = np.array(
    [75, 65.2, 63.3, 61.8, 59.9, 58, 56.2, 54.9, 53.3, 51.5, 49.7, 48.5, 46.9]
)
light_T2 *= 10

dark_T2 = np.array(
    [75, 66.6, 64.2, 62.5, 60.5, 58.9, 57.3, 55.9, 54.1, 52.2, 50.9, 49.1, 47.9]
)
dark_T2 *= 10

"""
------------------
Diodes
------------------
"""
"""Blue"""
N_B = np.arange(0, 11)

light_B = np.array(
    [1, 24.2, 31.7, 36.9, 41.8, 45.1, 48.8, 52.1, 55.5, 58.1, 61.6]
)
light_B *= 10

dark_B = np.array(
    [1, 28.2, 33.8, 39.5, 43.7, 47.1, 50.7, 53.1, 57, 60.2, 62.9]
)
dark_B *= 10

all_N_B = 16




"""Red"""
N_R = np.arange(0, 16)

light_R = np.array(
    [1, 24.3, 32.9, 40.5, 45.8, 50.7, 54.5, 59.1, 62.8, 66.2, 69.6, 72.9, 75.8, 78.8, 81.2, 84.2],
)
light_R *= 10

dark_R = np.array(
    [1, 30.2, 37.1, 43.2, 48.3, 52.9, 57.1, 60.8, 64.5, 67.2, 71.1, 74.1, 77.1, 79.9, 82.9, 85.4],
)
dark_R *= 10

all_N_R = 34


np.savez("data.npz", N=N_Y, light_Y=light_Y, dark_Y=dark_Y, light_G=light_G, dark_G=dark_G, N_T1=N_T1, light_T1=light_T1, dark_T1=dark_T1, N_T2=N_T2, light_T2=light_T2, dark_T2=dark_T2, N_B=N_B, light_B=light_B, dark_B=dark_B, all_N_B=all_N_B, N_R=N_R, light_R=light_R, dark_R=dark_R, all_N_R=all_N_R)
