"""Ablación: configuraciones A, B, C y D (plantilla sin probar).

Todas reutilizan los mismos clústeres y el mismo modelo de uplift de cada
partición, y la misma regla de puntaje (uplift observado en entrenamiento).
"""

import numpy as np

from phase3_cells import score_segments


def score_configurations(train, test, seed):
    """Puntaje de los clientes de prueba en cada configuración.

    train y test: diccionarios de arreglos de NumPy con los segmentos "cell"
    (tras la fusión), "level" y "cluster". train incluye además "y" y
    "treatment".
    """
    segments = {"A": "cell", "B": "level", "C": "cluster"}
    scores = {}
    for name, key in segments.items():
        table = score_segments(train[key], train["y"], train["treatment"])
        scores[name] = np.array([table[s] for s in test[key]])
    n = len(test["cell"])
    scores["D_all"] = np.zeros(n)                               # contactar a todos
    scores["D_random"] = np.random.default_rng(seed).random(n)  # un sorteo aleatorio
    return scores


def contributions(auuc):
    """Aporte de cada eje. auuc: diccionario con la AUUC de A, B y C."""
    return {"effect_axis": auuc["A"] - auuc["C"],
            "profile_axis": auuc["A"] - auuc["B"]}
