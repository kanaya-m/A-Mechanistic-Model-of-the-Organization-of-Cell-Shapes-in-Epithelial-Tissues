"""Make publication worthy figures of <P>, S and \Omega vs time"""

import numpy as np
import matplotlib.pyplot as plt

lw=2
fs=20
lp = 20

data = np.loadtxt('seed79_paper_fig.txt')
# data = time, mean P, std P, S, Omega

f, (ax1, ax2, ax3) = plt.subplots(3, 1, sharex=True)

ax1.plot(data[:,0], data[:,1], lw=lw, color='blue')
ax1.set_ylabel(r'$P$', fontsize=fs, rotation=0, labelpad=lp)
ax1.tick_params(axis='both', which='major', direction='in', length=10, \
               labelsize=fs)

ax2.plot(data[:,0], data[:,3], lw=lw, color='orange')
ax2.set_ylabel(r'$S$', fontsize=fs, rotation=0, labelpad=lp)
ax2.tick_params(axis='both', which='major', direction='in', length=10, \
               labelsize=fs)

ax3.plot(data[:,0], data[:,4], lw=lw, color='green')
ax3.set_ylabel(r'$\Omega$', fontsize=fs, rotation=0, \
               labelpad=lp)

ax3.set_xticks([0, 1500, 3000])
ax3.set_xlabel('Time step', fontsize=fs)
ax3.tick_params(axis='both', which='major', direction='in', length=10, \
               labelsize=fs)
