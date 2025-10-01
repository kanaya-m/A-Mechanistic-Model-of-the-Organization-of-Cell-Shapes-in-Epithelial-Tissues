"""Make publication worthy figures of initial and final configurations"""

import numpy as np
import matplotlib.pyplot as plt
import plot_configuration as pc

fs=20
a = 1.0
g = 20
L=20

data = np.loadtxt('VM_parameters.dat')
x, y, z_phi, z_pol = pc.create_meshgrid(data, a, g)
Ncticks = [-1, 0, 1]
Pcticks=[1, 2, 3]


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
pc.plot_polarization_contour(x, y, z_pol, fig, ax, fs, Pcticks, cbar=False)
ax.set_yticks([0, L], ['', 'L'])
ax.set_xticks([0, L], ['0', 'L'])
ax.set_aspect('equal', 'box')
ax.tick_params(axis='both', which='major', direction='in', length=10, \
                labelsize=fs)


fig = plt.figure()
ax = fig.add_axes([0.01, 0.1, 0.95, 0.8]) # main axes
P = pc.plot_new_order_param(x, y, z_phi, z_pol, fig, ax, fs)
pc.plot_polarization_contour(x, y, z_pol, fig, ax, fs, Pcticks)
ax.set_yticks([0, L], ['', 'L'])
ax.set_xticks([0, L], ['0', 'L'])
ax.set_aspect('equal', 'box')
ax.tick_params(axis='both', which='major', direction='in', length=10, \
                labelsize=fs)