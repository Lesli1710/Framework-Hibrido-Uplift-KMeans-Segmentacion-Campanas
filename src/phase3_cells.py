"""Fase 3: cruce de ejes, fusión de celdas pequeñas y puntaje (plantilla sin probar)."""

import numpy as np

import config


def observed_uplift(y, treatment):
    """Tasa de respuesta de los tratados menos la de los controles."""
    y, treatment = np.asarray(y), np.asarray(treatment)
    treated, control = treatment == 1, treatment == 0
    if not treated.any() or not control.any():
        raise ValueError("Cada brazo necesita al menos un cliente.")
    return y[treated].mean() - y[control].mean()


def is_valid_cell(y, treatment):
    """Comprueba el tamaño y los casos mínimos en ambos brazos."""
    y, treatment = np.asarray(y), np.asarray(treatment)
    # La clase menos frecuente se determina en cada brazo.
    for arm in (0, 1):
        outcome = y[treatment == arm]
        cases = min((outcome == 1).sum(), (outcome == 0).sum())
        if (len(outcome) < config.MIN_CUSTOMERS_PER_ARM
                or cases < config.MIN_CASES_PER_ARM):
            return False
    return True


def merge_small_cells(cluster, level, oof_effect, y, treatment, centroids):
    """Devuelve un mapa {(clúster, nivel): id de la celda fusionada}.

    Por implementar, en este orden, hasta que todas las celdas sean válidas:
      1. Tomar la celda no válida con menos clientes en su brazo más pequeño.
      2. Unirla al nivel contiguo del mismo clúster; si hay dos, al de efecto
         estimado medio más cercano.
      3. Si el clúster ya es una sola celda, unirlo al clúster de centroide
         más cercano.
    La regla nunca debe usar el uplift observado de las celdas.
    """
    raise NotImplementedError


def score_segments(segment, y, treatment):
    """Puntaje de cada segmento: su uplift observado en entrenamiento."""
    segment, y, treatment = map(np.asarray, (segment, y, treatment))
    return {s: observed_uplift(y[segment == s], treatment[segment == s])
            for s in np.unique(segment)}
