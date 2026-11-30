import numpy as np
import matplotlib.pyplot as plt
rows = 10
cols = 15
def life(rows, cols):
 field = np.random.randint(0,2, (rows, cols))
 while True:
     a = np.zeros((len(field), len(field[0])), dtype=int)
     for i in range(-1, 2):
        for j in range(-1, 2):
            if i == 0 and j == 0:
                continue
            a +=np.roll(np.roll(field, i, axis=0), j, axis=1)
     field_n = field.copy()
     field_n[(field == 0) & (a == 3)] = 1
     field_n[(field == 1) & ((a < 2) | (a > 3))] = 0
     field = field_n
     plt.imshow(field)
     plt.pause(1)
     plt.clf()
life(10, 15)