"""Produce publication worthy figures for the energy landscape"""

import numpy as np
import matplotlib.pyplot as plt

N = 225
a = 0.1
mu = 0.5

lw=2
fs=20

# determine three groups of normalized energy
# data = np.loadtxt('landscape_data.txt')
# E_total = data[:,0]
# P_total = data[:,1]
# k = data[:,2]
# th = data[:,3]

# meanP = P_total/N
# E = E_total*a**3/(meanP**2)/N*mu
# F = np.sort(E)
# a, b, c = F[0], F[200], F[400]

# print(a, b, c)
# #=====================================================


# low abs energy
A = np.loadtxt('CP_par_final_A=0.5207280823276823.txt')
B = np.loadtxt('CP_perp_final_A=0.5207280823276823.txt')
C = np.loadtxt('CO_par_final_A=0.5207280823276823.txt')
D = np.loadtxt('CO_perp_final_A=0.5207280823276823.txt')

# medium abs energy
E = np.loadtxt('CP_par_final_A=0.5619843682115624.txt')
F = np.loadtxt('CP_perp_final_A=0.5619843682115624.txt')
G = np.loadtxt('CO_par_final_A=0.5619843682115624.txt')
H = np.loadtxt('CO_perp_final_A=0.5619843682115624.txt')

# max abs energy
I = np.loadtxt('CP_par_final_A=0.5770210600462422.txt')
J = np.loadtxt('CP_perp_final_A=0.5770210600462422.txt')
K = np.loadtxt('CO_par_final_A=0.5770210600462422.txt')
L = np.loadtxt('CO_perp_final_A=0.5770210600462422.txt')

# parallel correlations
fig = plt.figure()
ax = fig.add_axes([0.15, 0.15, 0.75, 0.75]) # main axes
ax.plot(A[:,0], A[:,1], lw=lw, color='blue', marker='o',\
        label=r'$C_{P \parallel}(\varepsilon_1)$')
ax.plot(C[:,0], C[:,1], lw=lw, color='deepskyblue', marker='^',\
         label=r'$C_{\Omega \parallel}(\varepsilon_1)$')

ax.plot(E[:,0], E[:,1], lw=lw, color='purple', marker='o',\
         label=r'$C_{P \parallel}(\varepsilon_2)$')
ax.plot(G[:,0], G[:,1], lw=lw, color='orchid', marker='^',\
         label=r'$C_{\Omega \parallel}(\varepsilon_2)$')

ax.plot(I[:,0], I[:,1], lw=lw, color='red', marker='o',\
         label=r'$C_{P \parallel}(\varepsilon_3)$')
ax.plot(K[:,0], K[:,1], lw=lw, color='orange', marker='^',\
         label=r'$C_{\Omega \parallel}(\varepsilon_3)$')

ax.set_xlabel(r'$r$', fontsize=fs)
ax.set_ylabel(r'$C(r_{\parallel})/C(0)$', fontsize=fs)
ax.set_xticks([0, 0.5])
ax.tick_params(axis='both', which='major', direction='in', length=10, \
               labelsize=20)
# plt.legend(fontsize=fs, bbox_to_anchor=(1, 1))

# perpendicular correlations
fig = plt.figure()
ax = fig.add_axes([0.15, 0.15, 0.75, 0.75]) # main axes
ax.plot(B[:,0], B[:,1], lw=lw, color='blue', marker='o',\
        label=r'$C_{P}(\varepsilon_1)$')
ax.plot(D[:,0], D[:,1], lw=lw, color='deepskyblue', marker='^',\
         label=r'$C_{\Omega}(\varepsilon_1)$')

ax.plot(F[:,0], F[:,1], lw=lw, color='purple', marker='o',\
         label=r'$C_{P}(\varepsilon_2)$')
ax.plot(H[:,0], H[:,1], lw=lw, color='orchid', marker='^',\
         label=r'$C_{\Omega}(\varepsilon_2)$')

ax.plot(J[:,0], J[:,1], lw=lw, color='red', marker='o',\
         label=r'$C_{P}(\varepsilon_3)$')
ax.plot(L[:,0], L[:,1], lw=lw, color='orange', marker='^',\
         label=r'$C_{\Omega}(\varepsilon_3)$')

ax.set_xlabel(r'$r$', fontsize=fs)
ax.set_ylabel(r'$C(r_{\perp})/C(0)$', fontsize=fs)
ax.set_xticks([0, 0.5])
ax.tick_params(axis='both', which='major', direction='in', length=10, \
               labelsize=20)
plt.legend(fontsize=fs)
