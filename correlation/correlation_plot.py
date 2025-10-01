"""Make publication worthy figures of correlation function"""

import numpy as np
import matplotlib.pyplot as plt

lw=2
fs=20

# # Monte Carlo initial
# A = np.loadtxt('CP_par_initial_MC.txt')
# B = np.loadtxt('CP_perp_initial_MC.txt')
# C = np.loadtxt('CO_par_initial_MC.txt')
# D = np.loadtxt('CO_perp_initial_MC.txt')

# # Monte Carlo final
# A = np.loadtxt('CP_par_final_MC.txt')
# B = np.loadtxt('CP_perp_final_MC.txt')
# C = np.loadtxt('CO_par_final_MC.txt')
# D = np.loadtxt('CO_perp_final_MC.txt')

# # Vertex Model initial
# A = np.loadtxt('CP_par_initial_VM.txt')
# B = np.loadtxt('CP_perp_initial_VM.txt')
# C = np.loadtxt('CO_par_initial_VM.txt')
# D = np.loadtxt('CO_perp_initial_VM.txt')

# Vertex Model final
A = np.loadtxt('CP_par_final_VM.txt')
B = np.loadtxt('CP_perp_final_VM.txt')
C = np.loadtxt('CO_par_final_VM.txt')
D = np.loadtxt('CO_perp_final_VM.txt')

fig = plt.figure()
ax = fig.add_axes([0.15, 0.15, 0.7, 0.7]) # main axes
ax.plot(A[:,0], A[:,1], lw=lw, label=r'$C_{P \parallel}$')
ax.plot(B[:,0], B[:,1], lw=lw, label=r'$C_{P \perp}$')
ax.plot(C[:,0], C[:,1], lw=lw, label=r'$C_{\Omega \parallel}$')
ax.plot(D[:,0], D[:,1], lw=lw, label=r'$C_{\Omega \perp}$')
ax.set_xlabel(r'$r$', fontsize=fs)
ax.set_ylabel(r'$C(r)/C(0)$', fontsize=fs)
ax.set_yticks([0, 0.5, 1])
ax.set_xticks([0, 5, 10])
ax.tick_params(axis='both', which='major', direction='in', length=10, \
               labelsize=20)
plt.tight_layout()
# plt.legend(fontsize=fs)


