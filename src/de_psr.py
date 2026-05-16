"""
DE/rand/1/bin z adaptacją F metodą Population Success Rule (PSR).
"""

import numpy as np
from .de_base import DEBase


class DEPSR(DEBase):
    """DE z adaptacją F zgodnie z Population Success Rule."""

    def __init__(self, *args, F_init: float = 0.5, F_min: float = 0.01,
                 F_max: float = 2.0, damping: float = 1.0, **kwargs):
        super().__init__(*args, **kwargs)
        self.F = F_init
        self.F_min = F_min
        self.F_max = F_max
        self.damping = damping
        self._current_F = F_init

    def get_F(self, generation: int, pop: np.ndarray, fitness: np.ndarray,
              new_fitness: np.ndarray | None = None) -> float:
        return self._current_F

    def update_F(self, generation: int, pop: np.ndarray, fitness: np.ndarray,
                 new_pop: np.ndarray, new_fitness: np.ndarray) -> None:
        combined = np.concatenate([fitness, new_fitness])
        ranks = np.argsort(np.argsort(combined)) + 1  # 1-based ranks

        n = len(fitness)
        old_ranks = ranks[:n]
        new_ranks = ranks[n:]

        mean_old = np.mean(old_ranks)
        mean_new = np.mean(new_ranks)

        # Sygnał sukcesu: im niższe rangi nowej populacji, tym lepiej
        z = (mean_old - mean_new) / n

        self._current_F *= np.exp(self.damping * z)
        self._current_F = np.clip(self._current_F, self.F_min, self.F_max)
