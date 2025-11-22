import argparse
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
import matplotlib.pyplot as plt
from config_schema import ConfigSchema
from utils import *


def main(config):
    total_steps = int((config.interval[1] - config.interval[0]) / config.step)

    xs, ys = solve_Runge_Kutta_diff(
        config.equation,
        config.x0,
        config.y0_and_y0_dif,
        config.step,
        total_steps
    )
    y_actual = get_y_actual(xs)

    namings = ["x", "R-K (4)", "Exact value", "Error"]
    print(f"{namings[0]:>3}  {namings[1]:>15}  {namings[2]:>14}  {namings[3]:>8}")
    print("=" * 50)

    for i in range(len(xs)):
        value = ys[i][0]
        print(f"{xs[i]:6.2f}  {value:12.6f}  {y_actual[i]:12.6f}  {abs(value-y_actual[i]):12.3e}")

    plt.figure(figsize=(9,5))
    plt.plot(xs, [y[0] for y in ys], 'o-', label='Runge-Kutta (4)', markersize=3)
    plt.plot(xs, y_actual, '--', label='true values')
    plt.title(" Runge-Kutta (4) and true values plot")
    plt.xlabel("x")
    plt.ylabel("y(x)")
    plt.grid(True)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--config",
        help="Path to the configuration file",
        default="config.py"
    )
    args = parser.parse_args()

    file_path = Path(args.config)
    spec = spec_from_file_location("config", file_path)
    config = module_from_spec(spec)
    spec.loader.exec_module(config)

    if not hasattr(config, "get_config"):
        raise AttributeError("The configuration file must define a 'get_config' function.")
    
    config = ConfigSchema(**config.get_config())
    main(config)