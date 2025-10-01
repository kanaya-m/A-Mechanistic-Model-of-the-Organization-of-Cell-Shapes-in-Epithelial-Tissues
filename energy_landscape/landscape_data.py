"""Create data files for the energy landscape"""


import numpy as np
import matplotlib.pyplot as plt
import re
import os



def variables_from_directory_name(name):
    g = re.split('_', name)
    variable = []
    for item in g:
        h = re.split('-', item)
        variable.append(float(h[-1]))
    return variable

def find_config_k_th_energy(Dir, var_list):
    energy = np.loadtxt('%s/energy.dat' %(Dir))
    for file in os.listdir(Dir):
        # if file.startswith('config_start_time'):
        if file.startswith('config_end_time'):
            time = re.findall('\=(.*?)\.', file)
            time = int(time[0])
            data = np.loadtxt('%s/%s'%(Dir,file))
            polarization = data[:,3]
            k, th = find_k_theta(polarization)
            E = find_energy(energy, time)
            var_list.append([E, sum(polarization), k, th])
    return var_list

def find_k_theta(mag_data):
    mean = np.mean(mag_data)
    variance = np.var(mag_data)
    k = mean**2 / variance
    theta = variance/mean
    return k, theta


def find_energy(energy_data, time):
    for line in energy_data:
        if line[0] == time:
            return -line[2]

#=======================================================

theta_values = [1.0, 2.0, 3.0]


var_list = []
path = '../../../coulomb_gas/version50'
for Dir in os.listdir('%s'%(path)):
    # make sure to take only directories
    print(Dir)
    if os.path.isdir('%s/%s/' %(path, Dir)):
        # make sure the dir contain a param file
        if 'param_values.txt' in os.listdir('%s/%s/'%(path, Dir)):
            variables = variables_from_directory_name(Dir)
            find_config_k_th_energy('%s/%s'%(path, Dir), var_list)
data = np.array(var_list)
np.savetxt('landscape_data.txt', data)


plt.plot(data[:,0], data[:,1], 'bo')
