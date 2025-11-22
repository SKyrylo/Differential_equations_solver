import math
import numpy as np


def get_y_actual(x):
    return 2*np.exp(x) - 5*np.sin(x) + 2*np.cos(x)


def default_diff_equation(x, y):
    y1, y2 = y
    dy1 = y2
    dy2 = 4 * math.exp(x) - y1
    return np.array([dy1, dy2], dtype=float)


def solve_Runge_Kutta_diff(func, x0, y0, h, steps):
    x_values = [x0]
    y_values = [np.array(y0, dtype=float)]
    x = x0
    y = np.array(y0, dtype=float)
    for _ in range(steps):
        k1 = func(x, y)
        k2 = func(x + h/2.0, y + h*k1/2.0)
        k3 = func(x + h/2.0, y + h*k2/2.0)
        k4 = func(x + h, y + h*k3)
        y = y + (h/6.0) * (k1 + 2*k2 + 2*k3 + k4)
        x = x + h
        x_values.append(x)
        y_values.append(y.copy())
    return np.array(x_values), np.array(y_values)
