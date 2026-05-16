"""
Bazowy algorytm DE/rand/1/bin ze stałym F.
"""

import numpy as np
from dataclasses import dataclass, field
from typing import Callable


@dataclass
class DEResult:
    best_x: np.ndarray
    best_f: float
    history_best_f: list[float] = field(default_factory=list)
    history_mean_f: list[float] = field(default_factory=list)
    history_F: list[float] = field(default_factory=list)
    n_evals: int = 0


class DEBase:
    """Klasyczny DE/rand/1/bin ze stałym parametrem F."""

    def __init__(self, func: Callable, dim: int, bounds: tuple[float, float],
                 pop_size: int = 100, F: float = 0.5, CR: float = 0.9,
                 max_evals: int = 100_000, seed: int | None = None):
        self.func = func
        self.dim = dim
        self.lb, self.ub = bounds
        self.pop_size = pop_size
        self.F = F
        self.CR = CR
        self.max_evals = max_evals
        self.rng = np.random.default_rng(seed)
        self.seed = seed

    def _init_population(self) -> np.ndarray:
        return self.rng.uniform(self.lb, self.ub, size=(self.pop_size, self.dim))

    def _clip(self, x: np.ndarray) -> np.ndarray:
        return np.clip(x, self.lb, self.ub)

    def _mutate(self, pop: np.ndarray, idx: int, F: float) -> np.ndarray:
        idxs = list(range(self.pop_size))
        idxs.remove(idx)
        r1, r2, r3 = self.rng.choice(idxs, 3, replace=False)
        return pop[r1] + F * (pop[r2] - pop[r3])

    def _crossover(self, target: np.ndarray, mutant: np.ndarray) -> np.ndarray:
        trial = target.copy()
        j_rand = self.rng.integers(0, self.dim)
        for j in range(self.dim):
            if self.rng.random() < self.CR or j == j_rand:
                trial[j] = mutant[j]
        return trial

    def get_F(self, generation: int, pop: np.ndarray, fitness: np.ndarray,
              new_fitness: np.ndarray | None = None) -> float:
        """Zwraca F dla bieżącej generacji. W bazowej wersji — stałe."""
        return self.F

    def update_F(self, generation: int, pop: np.ndarray, fitness: np.ndarray,
                 new_pop: np.ndarray, new_fitness: np.ndarray) -> None:
        """Hook do aktualizacji F po selekcji. W bazowej wersji — nic."""
        pass

    def run(self) -> DEResult:
        pop = self._init_population()
        fitness = np.array([self.func(x) for x in pop])
        n_evals = self.pop_size

        history_best_f = [float(np.min(fitness))]
        history_mean_f = [float(np.mean(fitness))]
        history_F = [self.get_F(0, pop, fitness)]

        generation = 0
        while n_evals < self.max_evals:
            generation += 1
            current_F = self.get_F(generation, pop, fitness)

            new_pop = np.empty_like(pop)
            new_fitness = np.empty(self.pop_size)

            for i in range(self.pop_size):
                if n_evals >= self.max_evals:
                    new_pop[i] = pop[i]
                    new_fitness[i] = fitness[i]
                    continue
                mutant = self._clip(self._mutate(pop, i, current_F))
                trial = self._crossover(pop[i], mutant)
                trial = self._clip(trial)
                f_trial = self.func(trial)
                n_evals += 1

                if f_trial <= fitness[i]:
                    new_pop[i] = trial
                    new_fitness[i] = f_trial
                else:
                    new_pop[i] = pop[i]
                    new_fitness[i] = fitness[i]

            self.update_F(generation, pop, fitness, new_pop, new_fitness)
            pop = new_pop
            fitness = new_fitness

            history_best_f.append(float(np.min(fitness)))
            history_mean_f.append(float(np.mean(fitness)))
            history_F.append(current_F)

        best_idx = np.argmin(fitness)
        return DEResult(
            best_x=pop[best_idx],
            best_f=float(fitness[best_idx]),
            history_best_f=history_best_f,
            history_mean_f=history_mean_f,
            history_F=history_F,
            n_evals=n_evals,
        )
