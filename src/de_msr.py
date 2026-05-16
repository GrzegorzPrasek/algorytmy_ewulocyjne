"""
DE/rand/1/bin z adaptacją F metodą Median Success Rule (MSR).
"""

import numpy as np
from .de_base import DEBase


class DEMSR(DEBase):
    """DE z adaptacją F zgodnie z Median Success Rule."""

    def __init__(self, *args, F_init: float = 0.5, F_min: float = 0.01,
                 F_max: float = 2.0, target_success: float = 0.5,
                 damping: float = 1.0, **kwargs):
        super().__init__(*args, **kwargs)
        self.F = F_init
        self.F_min = F_min
        self.F_max = F_max
        self.target_success = target_success
        self.damping = damping
        self._current_F = F_init

    def get_F(self, generation: int, pop: np.ndarray, fitness: np.ndarray,
              new_fitness: np.ndarray | None = None) -> float:
        return self._current_F

    def update_F(self, generation: int, pop: np.ndarray, fitness: np.ndarray,
                 new_pop: np.ndarray, new_fitness: np.ndarray) -> None:
        median_old = np.median(fitness)
        n_success = np.sum(new_fitness < median_old)
        success_rate = n_success / len(new_fitness)

        if success_rate > self.target_success:
            self._current_F *= np.exp(self.damping * (success_rate - self.target_success))
        else:
            self._current_F *= np.exp(self.damping * (success_rate - self.target_success))

        self._current_F = np.clip(self._current_F, self.F_min, self.F_max)
