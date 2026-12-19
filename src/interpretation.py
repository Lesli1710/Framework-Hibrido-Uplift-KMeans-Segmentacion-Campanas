"""Interpretación: ¿dependen ambos ejes de las mismas variables? (plantilla sin probar)

Solo para Hillstrom y Lenta, cuyas variables pueden interpretarse. Una
correlación baja o nula apoya la complementariedad de los ejes; una alta
indicaría redundancia. Si el intervalo es amplio, el resultado no es concluyente.
"""

import numpy as np


def mean_abs_shap(shap_values):
    """Importancia de cada variable. shap_values: (clientes, variables)."""
    return np.abs(np.asarray(shap_values)).mean(axis=0)


def rank_correlation(effect_importance, profile_importance):
    """Coeficiente rho de Spearman entre ambos rankings de importancia."""
    from scipy import stats
    return stats.spearmanr(effect_importance, profile_importance)[0]


def shap_importances(uplift_model, cluster_classifier, x_test):
    """Por implementar: SHAP del modelo de uplift y de un clasificador que
    predice el clúster de K-Means."""
    raise NotImplementedError
