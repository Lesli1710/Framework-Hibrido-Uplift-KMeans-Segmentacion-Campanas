"""Evaluación: AUUC, prueba t corregida e intervalos bootstrap (plantilla sin probar)."""

import numpy as np

import config


def auuc(y, score, treatment):
    """AUUC normalizada. Los clientes con igual puntaje entran como un bloque."""
    from sklift.metrics import uplift_auc_score
    return uplift_auc_score(y_true=y, uplift=score, treatment=treatment)


def corrected_t_test(differences, test_train_ratio=3 / 7):
    """Prueba t corregida para remuestreo, bilateral (Nadeau y Bengio, 1999).

    differences: un aporte por partición. Con particiones 70/30, n2/n1 = 3/7.
    """
    from scipy import stats

    d = np.asarray(differences, dtype=float)
    j = len(d)
    variance = d.var(ddof=1)
    if variance == 0:
        raise ValueError("Las diferencias no tienen varianza.")
    t = d.mean() / np.sqrt((1 / j + test_train_ratio) * variance)
    return {"mean": d.mean(), "t": t, "df": j - 1,
            "p_value": 2 * stats.t.sf(abs(t), df=j - 1)}


def bootstrap_interval(statistic, treatment, seed):
    """Intervalo percentil bilateral, con remuestreo de clientes en cada brazo.

    statistic: función que recibe un arreglo con las posiciones de las filas.
    """
    rng = np.random.default_rng(seed)
    treatment = np.asarray(treatment)
    arms = [np.flatnonzero(treatment == a) for a in (0, 1)]
    values = [statistic(np.concatenate([rng.choice(a, size=len(a)) for a in arms]))
              for _ in range(config.N_BOOTSTRAP)]
    return np.quantile(values, [config.ALPHA / 2, 1 - config.ALPHA / 2])
