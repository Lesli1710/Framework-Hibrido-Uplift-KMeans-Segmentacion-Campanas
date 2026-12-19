# Datos

Ningún dataset se almacena en este repositorio. Cada uno se descarga de su fuente y se coloca en esta carpeta. Git ignora todo su contenido, salvo este archivo.

Las licencias se consultaron el 18 de diciembre de 2026. "No indicada" significa que no se encontró una licencia en las páginas consultadas, y no que los datos puedan redistribuirse libremente.

| Dataset | Dónde obtenerlo | Licencia | Archivo sugerido |
|---|---|---|---|
| Hillstrom | [Publicación original](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html) o `fetch_hillstrom` de scikit-uplift | No indicada | `data/hillstrom.csv` |
| Lenta | [`fetch_lenta`](https://www.uplift-modeling.com/en/latest/api/datasets/fetch_lenta.html) de scikit-uplift | No indicada | `data/lenta.csv` |
| Orange Belgium | [OpenML, id 45580](https://www.openml.org/search?type=data&id=45580); [repositorio de los autores](https://github.com/TheoVerhelst/Churn-Uplift-Dataset-Paper) | No indicada | `data/orange.csv` |
| Criteo v2.1 | [Criteo en Hugging Face](https://huggingface.co/datasets/criteo/criteo-uplift) o `fetch_criteo` de scikit-uplift | CC BY-NC-SA 4.0 (uso no comercial) | `data/criteo.csv` |

## Notas por dataset

- **Hillstrom.** Se usan solo los grupos `Womens E-Mail` (21 387) y `No E-Mail` (21 306). Los tamaños se contaron en la copia que distribuye scikit-uplift, porque el servidor original no respondió. Su total de 64 000 coincide con el de la publicación original.
- **Lenta.** La respuesta es `response_att` (visita a la tienda).
- **Orange Belgium.** La respuesta es el churn, que se modela como permanencia (1 − churn). Pendiente: revisar si alguna variable se registró después del tratamiento.
- **Criteo.** Se extrae una muestra del 10 %, estratificada por tratamiento × visita × conversión, con semilla 42. No se usa `percent10` de scikit-uplift, porque su documentación no indica cómo se selecciona esa muestra. Criteo señala que los datos se submuestrearon de forma no uniforme, por lo que no puede deducirse la incrementalidad original.

## Columnas que se excluyen de los predictores

Son respuestas o se registraron después del tratamiento:

| Dataset | Columnas excluidas |
|---|---|
| Hillstrom | `visit`, `conversion`, `spend` |
| Lenta | `response_att` |
| Criteo | `visit`, `conversion`, `exposure` |
| Orange Belgium | Pendiente de revisión |
