"""
Skrypt uruchamiający pełne eksperymenty.
Użycie: python -m experiments.run_all
"""

import json
import os
import sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from experiments.config import (
    DIMENSIONS, CEC_FUNCTIONS, N_RUNS, max_evals,
    POP_SIZE, CR, F_STATIC, F_INIT, F_MIN, F_MAX, BOUNDS, SEEDS,
)
from src.de_base import DEBase
from src.de_msr import DEMSR
from src.de_psr import DEPSR

# TODO: Podmienić na cecpy po instalacji
# from cecpy import cec2017


def get_cec_func(func_id: int, dim: int):
    """Zwraca callable dla danej funkcji CEC 2017."""
    # TODO: Użyć cecpy
    raise NotImplementedError("Zainstaluj cecpy i podłącz funkcje CEC 2017")


def run_single(algo_class, algo_name: str, func_id: int, dim: int, seed: int, **kwargs):
    func = get_cec_func(func_id, dim)
    algo = algo_class(
        func=func, dim=dim, bounds=BOUNDS,
        pop_size=POP_SIZE, CR=CR, max_evals=max_evals(dim),
        seed=seed, **kwargs
    )
    result = algo.run()
    return {
        "algorithm": algo_name,
        "function": func_id,
        "dimension": dim,
        "seed": seed,
        "best_f": result.best_f,
        "n_evals": result.n_evals,
        "history_best_f": result.history_best_f,
        "history_F": result.history_F,
    }


def main():
    os.makedirs("results", exist_ok=True)

    algorithms = [
        (DEBase, "DE-base", {"F": F_STATIC}),
        (DEMSR, "DE-MSR", {"F_init": F_INIT, "F_min": F_MIN, "F_max": F_MAX}),
        (DEPSR, "DE-PSR", {"F_init": F_INIT, "F_min": F_MIN, "F_max": F_MAX}),
    ]

    all_results = []

    for dim in DIMENSIONS:
        for func_id in CEC_FUNCTIONS:
            for algo_class, algo_name, kwargs in algorithms:
                for seed in SEEDS:
                    print(f"{algo_name} | f{func_id} | D={dim} | seed={seed}")
                    result = run_single(algo_class, algo_name, func_id, dim, seed, **kwargs)
                    all_results.append(result)

    output_path = os.path.join("results", "all_results.json")
    with open(output_path, "w") as f:
        json.dump(all_results, f, indent=2)
    print(f"Zapisano {len(all_results)} wyników do {output_path}")


if __name__ == "__main__":
    main()
