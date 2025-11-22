from pydantic import BaseModel
from typing import Tuple, Callable
import numpy as np


class ConfigSchema(BaseModel):
    x0: float
    y0_and_y0_dif: Tuple[float, float]
    interval: Tuple[float, float]
    step: float
    equation: Callable[[float, np.ndarray], np.ndarray]
