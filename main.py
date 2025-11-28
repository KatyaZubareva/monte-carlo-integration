from scipy.integrate import quad
from random import uniform
import numpy as np
import pandas as pd

# Функция для интегрирования
f = lambda x: x ** 2

# 1. Аналитическое решение
def analytical_method(a, b):
    result, error = quad(f, a, b)
    return result, error

# 2. Простое Монте-Карло
def monte_carlo_basic(a, b, N=1000):
    x = [uniform(a, b) for _ in range(N)]
    fx = [f(xi) for xi in x]
    return (b - a) * np.mean(fx)

# 3. Стратифицированное Монте-Карло
def monte_carlo_stratified(a, b, N=1000, strata=10):
    edges = np.linspace(a, b, strata + 1)
    total = 0
    for i in range(strata):
        a_i, b_i = edges[i], edges[i+1]
        n_i = N // strata
        x_i = [uniform(a_i, b_i) for _ in range(n_i)]
        avg_i = np.mean([f(x) for x in x_i])
        total += (b_i - a_i) * avg_i
    return total

# 4. Монте-Карло с выборкой по значимости
def sample_importance():
    pass

def pdf_importance():
    pass

def monte_carlo_importance():
    pass

# 5. Многократная выборка по значимости (MIS)
def monte_carlo_multiple_importance():
    pass

# 6. Русская рулетка
def monte_carlo_russian_roulette():
    pass

df = pd.DataFrame({
    'Метод интегрирования': ['Аналитическое решение', 'Простое Монте-Карло', 'Стратифицированное Монте-Карло',
                             'Монте-Карло с выборкой по значимости', 'Многократная выборка по значимости', 'Русская рулетка'],
    'N':['sa','lk', 'sa','lk', 'sa','lk'],
    'Оценка интеграла': [1, 2, 1, 2, 1, 2],
    'Абсолютная ошибка': [2, 4, 2, 4, 2, 4],
    'Относительная ошибка, %': [2, 4, 2, 4, 2, 4]
})

html = df.style.hide(axis="index")
