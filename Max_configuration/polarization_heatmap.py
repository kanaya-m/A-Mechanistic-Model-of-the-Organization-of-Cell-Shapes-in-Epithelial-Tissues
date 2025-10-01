"""Make publication worthy figures of initial and final configurations"""

import numpy as np
import matplotlib.pyplot as plt
import plot_configuration as pc

fs=20

data = np.loadtxt('config_time=1.txt')
Pcticks = [1.0, 2.0, 3.0]
Octicks = [-2, -1, 0, 1, 2]


# data = np.loadtxt('config_time=3000.txt')
# Pcticks = [1.0, 2.0, 3.0]
# Octicks = [ 0, 1, 2]


fig = plt.figure()
ax = fig.add_axes([0.1, 0.1, 0.75, 0.8]) # main axes
P = pc.plot_polarization(data, fig, ax, Pcticks, fs)
pc.plot_arrow(data)
ax.set_yticks([0, 20], ['', 'L'])
ax.set_xticks([0, 20], ['0', 'L'])
ax.tick_params(axis='both', which='major', direction='in', length=10, \
                labelsize=fs)


fig = plt.figure()
ax = fig.add_axes([0.1, 0.1, 0.85, 0.8]) # main axes
P = pc.plot_weighted_nematic(data, fig, ax, Octicks, fs)
pc.plot_polarization_contour(data, fig, ax, Pcticks, fs)
ax.set_yticks([0, 20], ['', 'L'])
ax.set_xticks([0, 20], ['0', 'L'])
ax.tick_params(axis='both', which='major', direction='in', length=10, \
                labelsize=fs)