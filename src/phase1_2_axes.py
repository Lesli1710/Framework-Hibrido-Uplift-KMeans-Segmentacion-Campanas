"""Fases 1 y 2: eje de perfil y eje de efecto (plantilla sin probar).

Todo se ajusta solo con la parte de entrenamiento de cada partición.
"""

import numpy as np

import config


def fit_profile_axis(x_train_scaled, seed):
    """Ajusta K-Means y elige k por silueta en una submuestra de entrenamiento."""
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score

    best_score, best_model = -np.inf, None
    for k in config.K_RANGE:
        model = KMeans(n_clusters=k, n_init=config.N_INIT, random_state=seed)
        labels = model.fit_predict(x_train_scaled)
        size = min(config.SILHOUETTE_SAMPLE, len(x_train_scaled))
        score = silhouette_score(x_train_scaled, labels,
                                 sample_size=size, random_state=seed)
        if score > best_score:
            best_score, best_model = score, model
    return best_model


def fit_effect_axis(x_train, y_train, treatment_train, seed):
    """Elige el estimador de uplift y lo devuelve con los efectos fuera de pliegue.

    Por implementar:
      1. Candidatos: T-learner y X-learner (LightGBM) y bosque causal.
      2. Validación cruzada de 5 pliegues, estratificada por tratamiento y respuesta.
      3. Conservar el candidato con mayor AUUC de validación.
      4. Devolver (modelo reajustado en todo el entrenamiento, efectos fuera de pliegue).
    """
    raise NotImplementedError("Pendiente: grilla de hiperparámetros (Anexo D de la tesis).")


def effect_cutpoints(oof_effect):
    """Puntos de corte globales, calculados una vez sobre todo el entrenamiento."""
    probs = np.linspace(0, 1, config.N_QUANTILES + 1)[1:-1]
    return np.quantile(oof_effect, probs)


def effect_level(effect, cutpoints):
    """0 = efecto bajo; N_QUANTILES - 1 = efecto alto."""
    return np.digitize(effect, cutpoints)
