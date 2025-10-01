"""Make publication worthy figures of initial and final configurations"""

import numpy as np
import matplotlib.pyplot as plt
import plot_configuration as pc

fs=20
a = 0.1
g = 15

# data = np.loadtxt('theta=1.0.dat')
# x, y, z_phi, z_pol = pc.create_meshgrid(data, a, g)
# Ncticks = [-1, 0, 1]


# data = np.loadtxt('theta=2.0.dat')
# x, y, z_phi, z_pol = pc.create_meshgrid(data, a, g)
# Ncticks = [-1, 0, 1]

data = np.loadtxt('theta=3.0.dat')
x, y, z_phi, z_pol = pc.create_meshgrid(data, a, g)
Ncticks = [-1, 0, 1]


fig = plt.figure()
ax = fig.add_axes([0.01, 0.1, 0.85, 0.8]) # main axes
P = pc.plot_meshgrid_polarization(x, y, z_pol, fig, ax, fs)
pc.plot_arrow(data)
ax.set_yticks([0, 1.5], ['', 'L'])
ax.set_xticks([0, 1.5], ['0', 'L'])
ax.set_aspect('equal', 'box')
ax.tick_params(axis='both', which='major', direction='in', length=10, \
                labelsize=fs)


fig = plt.figure()
ax = fig.add_axes([0.01, 0.1, 0.85, 0.8]) # main axes
P = pc.plot_nematic_order_param(x, y, z_phi, fig, ax, fs, Ncticks)
pc.plot_polarization_contour(x, y, z_pol, fig, ax, fs, cbar=False)
ax.set_yticks([0, 1.5], ['', 'L'])
ax.set_xticks([0, 1.5], ['0', 'L'])
ax.set_aspect('equal', 'box')
ax.tick_params(axis='both', which='major', direction='in', length=10, \
                labelsize=fs)


fig = plt.figure()
ax = fig.add_axes([0.01, 0.1, 0.95, 0.8]) # main axes
P = pc.plot_new_order_param(x, y, z_phi, z_pol, fig, ax, fs)
pc.plot_polarization_contour(x, y, z_pol, fig, ax, fs)
ax.set_yticks([0, 1.5], ['', 'L'])
ax.set_xticks([0, 1.5], ['0', 'L'])
ax.set_aspect('equal', 'box')
ax.tick_params(axis='both', which='major', direction='in', length=10, \
                labelsize=fs)