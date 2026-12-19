# Framework híbrido de segmentación por perfil y efecto causal (K-Means y uplift)

**Validación por ablación en experimentos aleatorizados públicos de marketing directo y retención**

Tesis de la Maestría en Inteligencia Artificial, Universidad Nacional Mayor de San Marcos (UNMSM), Lima, Perú.
Autora: Lesli Elvira Diaz Quispe.

> **Estado: etapa de diseño.** Los experimentos aún no se han ejecutado. Este repositorio contiene el diseño, el plan de evaluación y plantillas de código. No reporta resultados.

## Contenido

- [Descripción general](#descripción-general)
- [Arquitectura del framework](#arquitectura-del-framework)
- [Datasets](#datasets)
- [Protocolo de ablación](#protocolo-de-ablación)
- [Resultados principales](#resultados-principales)
- [Configuración experimental](#configuración-experimental)
- [Instalación](#instalación)
- [Uso](#uso)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Ética y gobernanza de datos](#ética-y-gobernanza-de-datos)
- [Licencia](#licencia)
- [Cómo citar](#cómo-citar)

## Descripción general

La segmentación de clientes suele seguir uno de dos criterios: quién es el cliente (perfil) o cuánto cambia su conducta la campaña (efecto causal o uplift). El framework mantiene ambos como ejes separados, los cruza en celdas y mide qué aporta cada uno.

El estudio no supone que un eje sea mejor que el otro: todas las hipótesis son bilaterales. Combinar segmentación y uplift no es nuevo. El aporte consiste en reunir en un mismo estudio el cruce de los dos ejes, la ablación de cada uno, varios rubros (incluido el churn en telecomunicaciones) y el contraste entre medir por visita y por conversión.

## Arquitectura del framework

![Framework de dos ejes y su validación por ablación](figures/framework_dos_ejes.png)

| Fase | Qué hace | Salida |
|---|---|---|
| 0. Diagnóstico | Verifica si el efecto del tratamiento es heterogéneo, con predicciones fuera de pliegue | Diferencia de uplift entre los cuantiles extremos |
| 1. Eje de perfil | K-Means, con k de 3 a 8 elegido por silueta | Clúster de cada cliente |
| 2. Eje de efecto | T-learner, X-learner o bosque causal, elegido por validación cruzada de 5 pliegues; corte en q = 3 cuantiles | Nivel de efecto de cada cliente |
| 3. Cruce y puntaje | Cruza ambos ejes, fusiona las celdas pequeñas y asigna a cada celda su uplift observado en entrenamiento | Puntaje de cada celda |
| 4. Priorización | Ordena las celdas por puntaje | Orden de contacto y perfil de cada grupo |

Una celda es válida si cada brazo tiene al menos 200 clientes y al menos 5 casos de la clase menos frecuente de la respuesta. Las celdas más pequeñas se fusionan con una regla fija que nunca usa el uplift observado.

## Datasets

| Dataset | Contexto | Registros usados | Tratados | Respuesta principal |
|---|---|---|---|---|
| Hillstrom | Correo electrónico | 42 693 (Womens E-Mail frente a No E-Mail) | 50,1 % | Compra |
| Lenta | Cadena de supermercados | 687 029 | 75 % | Visita a la tienda |
| Orange Belgium | Retención en telecomunicaciones | 11 896 | 75,74 % | Permanencia (1 − churn) |
| Criteo v2.1 | Publicidad digital | Muestra estratificada del 10 % de 13 979 592 | 85 % | Conversión |

Ningún dataset se almacena en este repositorio. Las fuentes están en [data/README.md](data/README.md), y las licencias y citas, en [ATTRIBUTION.md](ATTRIBUTION.md).

## Protocolo de ablación

| Configuración | Eje de perfil | Eje de efecto | Segmentos |
|---|:---:|:---:|---|
| A. Framework completo | Sí | Sí | Hasta k × q celdas |
| B. Sin eje de perfil (solo uplift) | No | Sí | q cuantiles |
| C. Sin eje de efecto (solo K-Means) | Sí | No | k clústeres |
| D. Sin ejes | No | No | Un segmento (contactar a todos) o puntaje aleatorio |

- Aporte del eje de efecto = AUUC(A) − AUUC(C)
- Aporte del eje de perfil = AUUC(A) − AUUC(B)

Todas las configuraciones comparten las mismas 10 particiones 70/30 estratificadas (semillas 42 a 51), el mismo k, el mismo modelo de uplift, la misma regla de puntaje y los mismos controles contra la fuga de datos. Cada aporte se contrasta con la prueba t corregida para remuestreo de Nadeau y Bengio (1999), en versión bilateral.

## Resultados principales

**Pendientes.** Los experimentos aún no se han ejecutado. Las tablas y figuras se agregarán a `results/` y `figures/` cuando existan.

Límites conocidos, declarados antes de la ejecución:

- **Orange Belgium** tiene pocos clientes para un efecto promedio muy pequeño, por lo que un resultado nulo puede deberse solo a la falta de datos.
- **Hillstrom** tiene pocas compras (122 entre 21 306 controles), por lo que sus resultados por conversión también tienen baja potencia. Los resultados por visita no comparten este problema.

## Configuración experimental

| Elemento | Valor |
|---|---|
| Particiones | 10 divisiones 70/30 estratificadas, semillas 42 a 51 |
| K-Means | `n_init = 10`; silueta calculada sobre 10 000 clientes de entrenamiento |
| Selección del modelo de uplift | Validación cruzada de 5 pliegues, por AUUC de validación |
| Algoritmo base | LightGBM |
| Métrica principal | AUUC normalizada (`uplift_auc_score` de scikit-uplift); Qini es descriptivo |
| Bootstrap | 1 000 réplicas, intervalos bilaterales al 95 % |
| Versiones de Python y de las librerías | Pendiente |
| Hardware | Pendiente |

## Instalación

```bash
git clone https://github.com/Lesli1710/Framework-Hibrido-Uplift-KMeans-Segmentacion-Campanas.git
cd Framework-Hibrido-Uplift-KMeans-Segmentacion-Campanas
python -m venv .venv
# Windows: .venv\Scripts\activate   Linux o macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## Uso

Los scripts de `src/` son **plantillas**. Fijan la interfaz y las reglas de cada fase. Los pasos sin implementar lanzan `NotImplementedError`, y las funciones auxiliares aún no se han probado.

El orden previsto es:

1. `src/phase0_diagnosis.py`: heterogeneidad del efecto.
2. `src/phase1_2_axes.py`: ejes de perfil y de efecto.
3. `src/phase3_cells.py`: cruce, fusión y puntaje.
4. `src/ablation.py`: configuraciones A, B, C y D.
5. `src/evaluation.py`: AUUC, prueba t corregida e intervalos bootstrap.
6. `src/interpretation.py`: rankings SHAP de ambos ejes.

## Estructura del repositorio

```
.
├── README.md
├── ATTRIBUTION.md          # datasets, licencias y citas
├── LICENSE                 # MIT, solo para el código
├── requirements.txt
├── data/
│   └── README.md           # cómo obtener cada dataset
├── docs/
│   ├── Informe_Tesis_Avance.pdf
│   └── Paper_Tesis_IEEE.pdf
├── figures/
│   └── framework_dos_ejes.png
├── results/                # sin resultados hasta ejecutar los experimentos
└── src/
    ├── config.py
    ├── phase0_diagnosis.py
    ├── phase1_2_axes.py
    ├── phase3_cells.py
    ├── ablation.py
    ├── evaluation.py
    └── interpretation.py
```

## Ética y gobernanza de datos

- El estudio usa solo datasets públicos de experimentos aleatorizados. No usa datos internos de ninguna empresa.
- Los datos crudos no se suben a este repositorio. Cada persona los descarga de su fuente y acepta sus condiciones.
- Ordenar clientes según cuánto cambia su conducta una campaña exige un grupo control y respetar la voluntad de quienes no desean ser contactados.
- **Declaración de uso de inteligencia artificial.** En la elaboración de este trabajo se ha utilizado un asistente de inteligencia artificial generativa (Claude, de Anthropic) como apoyo para organizar el contenido, redactar borradores, dar formato a los documentos, estructurar el repositorio y realizar el cribado inicial de la revisión de literatura. Asimismo, se revisó y validó críticamente el contenido generado, y las decisiones de diseño de la investigación corresponden a la autora, quien asume la responsabilidad académica del trabajo. Las fuentes pendientes de verificación se encuentran señaladas en el texto y serán contrastadas con el documento original antes de la versión final. El uso de esta herramienta no constituye coautoría.

## Licencia

La [licencia MIT](LICENSE) cubre **solo el código**. La tesis y el paper de `docs/` y las figuras pertenecen a la autora. Los datasets conservan sus propias condiciones, detalladas en [ATTRIBUTION.md](ATTRIBUTION.md).

## Cómo citar

```bibtex
@unpublished{diazquispe2026framework,
  author = {Diaz Quispe, Lesli Elvira},
  title  = {Framework híbrido de segmentación por perfil y efecto causal (K-Means y uplift) para campañas de marketing directo y retención: validación por ablación en experimentos aleatorizados públicos},
  year   = {2026},
  note   = {Tesis de maestría en desarrollo, Universidad Nacional Mayor de San Marcos}
}
```
