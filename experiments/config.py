"""Konfiguracja eksperymentów."""

# Wymiary
DIMENSIONS = [10, 30]

# Funkcje CEC 2017: f1–f30 (f2 zdeprecjonowana — niestabilna)
CEC_FUNCTIONS = [i for i in range(1, 31) if i != 2]

# Liczba niezależnych powtórzeń
N_RUNS = 30

# Budżet ewaluacji: 10^4 * D
def max_evals(dim: int) -> int:
    return 10_000 * dim

# Parametry DE
POP_SIZE = 100
CR = 0.9
F_STATIC = 0.5

# Parametry adaptacji
F_INIT = 0.5
F_MIN = 0.01
F_MAX = 2.0

# Ograniczenia przestrzeni (CEC 2017)
BOUNDS = (-100.0, 100.0)

# Ziarna PRNG — lista ziaren dla powtarzalności
SEEDS = list(range(1, N_RUNS + 1))
