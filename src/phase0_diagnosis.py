"""Fase 0: ¿es heterogéneo el efecto del tratamiento? (plantilla sin probar)

Usa estimaciones del efecto fuera de pliegue y solo datos de entrenamiento.
No detiene el proceso: todas las configuraciones se ejecutan en todos los
datasets, para no seleccionar resultados. La hipótesis HE1 se decide en el
conjunto de prueba, no aquí.
"""

from phase3_cells import observed_uplift


def uplift_gap(level, y, treatment):
    """Uplift observado del nivel de efecto más alto menos el del más bajo.

    level, y, treatment: arreglos de NumPy de igual longitud. Los niveles son
    enteros; 0 corresponde al menor efecto estimado.
    """
    top, bottom = level == level.max(), level == level.min()
    return (observed_uplift(y[top], treatment[top])
            - observed_uplift(y[bottom], treatment[bottom]))
