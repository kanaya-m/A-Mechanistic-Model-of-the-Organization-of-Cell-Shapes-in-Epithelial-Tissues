"""Plot configuration"""

import numpy as np
import matplotlib.pyplot as plt


def plot_arrow(data):
    # plot arrows to represent orientation
    arrows = []
    for dip in data:
        x, y, th, f = dip[0], dip[1], dip[2], dip[3]
        arrows.append([x, y, np.cos(th), np.sin(th), f])
        arrows.append([x, y, np.cos(th+np.pi), np.sin(th+np.pi), f])
    A = np.array(arrows)
    plt.quiver(A[:,0], A[:,1], A[:,2], A[:,3], \
                angles='xy', pivot='tail', scale=50)

def plot_arrow_inequal(data):
    # plot arrows to represent orientation
    arrows = []
    for dip in data:
        x, y, th, f = dip[0], dip[1], dip[2], dip[3]
        arrows.append([x, y, np.cos(th), np.sin(th), f])
        arrows.append([x, y, np.cos(th+np.pi), np.sin(th+np.pi), f])
    A = np.array(arrows)
    plt.quiver(A[:,0], A[:,1], A[:,2], A[:,3], \
                angles='xy', pivot='tail', scale=30*A[:,4] )

def plot_polarization(data, fig, ax, cticks, fs):
    P = ax.tricontourf(data[:,0], data[:,1], data[:,3], cmap='summer')
    cbar = fig.colorbar(P, shrink=1, aspect=20, fraction=.12, pad=.02)
    cbar.ax.tick_params(labelsize=fs)
    cbar.set_ticks(cticks)

def plot_polarization_contour(data, fig, ax, cticks, fs):
    P = ax.tricontour(data[:,0], data[:,1], data[:,3], cmap='gray_r')
    cbar = fig.colorbar(P, shrink=1, aspect=20, fraction=.12, pad=.02)
    cbar.ax.tick_params(labelsize=fs)
    cbar.set_ticks(cticks)

def plot_nematic(data):
    plt.tricontourf(data[:,0], data[:,1], find_nematic(data[:,2]), \
                    cmap='Spectral_r', vmin=-1, vmax=1)
    plt.colorbar()

def plot_weighted_nematic(data, fig, ax, cticks, fs):
    P = ax.tricontourf(data[:,0], data[:,1], \
                    find_weighted_nematic(data[:,3], data[:,2]), \
                    cmap='Spectral_r')
    cbar = fig.colorbar(P, shrink=1, aspect=20, fraction=.12, pad=.02)
    cbar.ax.tick_params(labelsize=fs)
    cbar.set_ticks(cticks)

def find_nematic_eigenvalue(phi_data):
    Q11 = np.mean((np.cos(phi_data))**2-0.5)
    Q22 = np.mean((np.sin(phi_data))**2-0.5)
    Q12 = np.mean(np.cos(phi_data) * np.sin(phi_data))
    """Calculating eigenvalues"""
    lambda1 = 0.5*(-(Q11+Q22)+((Q11+Q22)**2-4*(Q11*Q22-Q12**2))**0.5)
    return lambda1

def find_nematic(phi):
    lambda1 = find_nematic_eigenvalue(phi)
    Q = (2*( (np.cos(lambda1))**2 * np.cos(2*phi)\
                        + (np.sin(phi))**2 + lambda1*np.sin(2*phi) )-1)
    return Q

def find_weighted_nematic(pol, phi):
    lambda1 = find_nematic_eigenvalue(phi)
    avg_p = np.mean(pol)
    Q = pol*(2*( (np.cos(lambda1))**2 * np.cos(2*phi)\
                        + (np.sin(phi))**2 + lambda1*np.sin(2*phi) )-1)
    return Q/avg_p

