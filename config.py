from utils import default_diff_equation


def get_config():
    return {
        "x0": 0.0,
        "y0_and_y0_dif": (4.0, -3.0),
        "interval": [0, 1],
        "step": 0.1,
        "equation": default_diff_equation
    }
