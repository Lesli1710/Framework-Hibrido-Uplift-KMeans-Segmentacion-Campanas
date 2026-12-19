"""Decisiones de diseño fijadas antes de ejecutar los experimentos."""

SEEDS = list(range(42, 52))        # 10 particiones
TEST_SIZE = 0.30
K_RANGE = range(3, 9)              # clústeres del eje de perfil
N_INIT = 10
SILHOUETTE_SAMPLE = 10_000
N_QUANTILES = 3                    # eje de efecto: bajo, medio y alto
CV_FOLDS = 5
MIN_CUSTOMERS_PER_ARM = 200
MIN_CASES_PER_ARM = 5              # de la clase menos frecuente de la respuesta
N_BOOTSTRAP = 1_000
N_RANDOM_SCORES = 100              # versión aleatoria de la configuración D
ALPHA = 0.05

# Respuestas y variables posteriores al tratamiento: no se usan como predictores.
EXCLUDED_COLUMNS = {
    "hillstrom": ["visit", "conversion", "spend"],
    "lenta": ["response_att"],
    "criteo": ["visit", "conversion", "exposure"],
    "orange": None,                # pendiente: revisar variables posteriores al tratamiento
}
