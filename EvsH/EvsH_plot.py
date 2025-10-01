"""Make publication worthy figures of E vs H"""

import numpy as np
import matplotlib.pyplot as plt

lw=2
fs=20
mu = 0.5

# lattice constant in simulations



# Monte carlo data
# # E, P, hxx, hyy, hxy, k, theta
# M = np.loadtxt('E_vs_H_theta=1.0.txt')
# M = np.loadtxt('E_vs_H_theta=2.0.txt')
# M = np.loadtxt('E_vs_H_theta=3.0.txt')

# l = 0.1
# N = 225
# E = M[:,0]
# P = M[:,1]
# meanP = P/N
# hxx = M[:,2]
# hyy = M[:,3]
# hxy = M[:,4]
# k = M[:,5]
# theta = M[:,6]
# xxyy_ticks = [-0.00325, -0.00275]
# xxyy_ticklabels = ['-3.25e-3', '-2.75e-3']
# xy_ticks = [0, 2e-5]
# xy_ticklabels = ['0', '2e-5']

# Vertex model data # seed, P, E, hxx, hyy, hxy, k, theta

V = np.loadtxt('energy_polarization.txt')
l = 1.0
N = 400
P = V[:,1]
meanP = P/N
E = V[:,2]
hxx = V[:,3]
hyy = V[:,4]
hxy = V[:,5]
k = V[:,6]
theta = V[:,7]
xxyy_ticks = [-0.0025, -0.0020]
xxyy_ticklabels = ['-2.5e-3', '-2e-3']
xy_ticks = [0.0005, 0.0010]
xy_ticklabels = ['5e-4', '10e-4']

#==============================================================================

fig = plt.figure()
ax = fig.add_axes([0.2, 0.17, 0.75, 0.75]) # main axes
P = ax.scatter((hxx+hyy)*l**3/np.mean(meanP)*mu/N,\
               E*l**3/(np.mean(meanP))**2*mu/N, c=theta)
cbar = fig.colorbar(P, shrink=1, aspect=20, fraction=.12,pad=.02)
cbar.ax.tick_params(labelsize=20)
cbar.ax.set_title(r'$\theta$', fontsize=fs)
ax.set_xlabel(r'$(h_{xx}+h_{yy}) \mu \ell^3/ N d^2 \langle P \rangle$', fontsize=fs)
ax.set_ylabel(r'$\mu \varepsilon$', fontsize=fs)
ax.set_xticks(xxyy_ticks, xxyy_ticklabels)
ax.tick_params(axis='both', which='major', direction='in', length=10, \
               labelsize=20)

    
    
fig = plt.figure()
ax = fig.add_axes([0.2, 0.17, 0.75, 0.75]) # main axes
P = ax.scatter((hxy)*l**3/np.mean(meanP)*mu/N, 
               E*l**3/(np.mean(meanP))**2*mu/N, c=theta)
cbar = fig.colorbar(P, shrink=1, aspect=20, fraction=.12,pad=.02)
cbar.ax.tick_params(labelsize=20)
cbar.ax.set_title(r'$\theta$', fontsize=fs)
ax.set_xlabel(r'$ h_{xy} \mu \ell^3/ N d^2 \langle P \rangle$', fontsize=fs)
ax.set_ylabel(r'$\mu \varepsilon$', fontsize=fs)
ax.set_xticks(xy_ticks, xy_ticklabels)
ax.tick_params(axis='both', which='major', direction='in', length=10, \
               labelsize=20)

