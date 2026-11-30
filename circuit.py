import numpy as np
import sympy as sp
from sympy.abc import s,t
import itertools
import matplotlib.pyplot as plt

def numeric_dirac(val): return np.where(np.isclose(val, 0), np.inf, 0.0)
def parallel_resistance(z1, z2): return 1/((1/z1) + (1/z2))
def voltage_divider(z1, z2, Vs): return Vs*z2/(z1 + z2)

def step_response(tf):
    step_response = sp.inverse_laplace_transform(sp.apart(sp.cancel(sp.together(tf/s)), s), s, t)
    step_response = sp.powsimp(sp.expand(step_response.rewrite(sp.exp)), combine='exp')
    tt = np.linspace(0, 10, num=1000)
    f = sp.lambdify(t, step_response, modules=[{'DiracDelta': numeric_dirac}, 'numpy'])
    return tt, f(tt)

def freq_response(tf):
    w = sp.symbols('w')
    tf = sp.lambdify(w, sp.Abs(tf.subs([(s, sp.I*w)])))
    ff = np.linspace(0.01, 2, num=100)*2*np.pi
    freq_response = tf(ff)
    if type(freq_response) is int:
        freq_response = np.repeat(freq_response, len(ff))
    return ff, freq_response

z0, z1, z2, z3, z4, z5, Vo = sp.symbols('z0 z1 z2 z3 z4 z5 Vo')
z_thev = parallel_resistance(parallel_resistance(z1,z2) + z3, z4)+z5
V_thev = voltage_divider(parallel_resistance(z1, z2)+z3, z4, voltage_divider(z1, z2, Vo))
alpha = sp.simplify(V_thev/Vo)
tf = sp.solve(sp.Eq(V_thev, -z_thev/z0), Vo)[0]
combinations = list(itertools.product(*[[1, 1*s, 1/s] for _ in range(0, 6)]))
transfer_functions = []
labels = []
for circuit_combination in combinations:
    new_tf = tf
    label_str = ''
    for i, var in enumerate(new_tf.free_symbols):
        label_str += f'{str(var)}={str(circuit_combination[int(str(var)[1])])} '
        new_tf = new_tf.subs([(str(var), circuit_combination[int(str(var)[1])])])
    if not new_tf in transfer_functions:
        transfer_functions.append(new_tf)
        labels.append(label_str)

rng = np.random.default_rng()
selected_plots = [int(rng.uniform(0, len(transfer_functions))) for _ in range(0, 3)]

for i, tf in enumerate(transfer_functions):
    if i == 0 or i in selected_plots: 
        plt.title(f'{str(tf)} Step Response')
        plt.plot(*step_response(tf), label=labels[i])
        plt.legend()
        plt.grid()
        plt.xlabel('time (s)')
        plt.ylabel('Response (V)')
        plt.savefig(f'{i}_step_response')
        plt.clf()
    if i == 0 or i in selected_plots: 
        plt.title(f'{str(tf)} Frequency Response')
        plt.plot(*freq_response(tf), label=labels[i])
        plt.legend()
        plt.grid()
        plt.xlabel('Frequency (Hz)')
        plt.ylabel('Response (V)')
        plt.savefig(f'{i}_frequency_response')
        plt.clf()