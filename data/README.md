# Datos del Proyecto

Esta carpeta contiene todos los datos utilizados y generados por el proyecto.

## Estructura

```
data/
├── raw/                    # Datos sin procesar
│   └── dataset.csv        # Dataset original con frases y categorías
│
└── processed/             # Datos procesados
    ├── embeddings/        # Embeddings en formato numpy
    │   ├── dataset_manipulacion_embeddings.npy
    │   ├── dataset_manipulacion_frases.npy
    │   └── dataset_manipulacion_etiquetas.npy
    |   ├── embeddings.tsv     # Embeddings en formato TSV simple
    |   ├── dataset_manipulacion_vectors.tsv      # Vectores para TensorBoard
    |   ├── dataset_manipulacion_metadata.tsv      # Metadatos para TensorBoard
    |   └── dataset_manipulacion_completo.tsv      # Dataset completo con embeddings
```

## Descripción de Archivos

### Datos Raw (`raw/`)
- **dataset.csv**: Dataset original con las columnas:
  - `frase`: Texto de la frase
  - `categoria`: Etiqueta (`manipulacion` o `no_manipulacion`)

### Datos Procesados (`processed/`)

#### Embeddings Numpy (`embeddings/`)
- **dataset_manipulacion_embeddings.npy**: Array numpy con los embeddings (339, 768)
- **dataset_manipulacion_frases.npy**: Lista de frases correspondientes
- **dataset_manipulacion_etiquetas.npy**: Lista de etiquetas correspondientes

#### Archivos TSV
- **embeddings.tsv**: Embeddings en formato TSV simple (sin metadatos)
- **dataset_manipulacion_vectors.tsv**: Vectores de embeddings para visualización en TensorBoard Projector
- **dataset_manipulacion_metadata.tsv**: Metadatos (frase, categoría, longitud, palabras, índice) para TensorBoard
- **dataset_manipulacion_completo.tsv**: Dataset completo con metadatos y todas las dimensiones de embeddings

## Uso

Los archivos se generan automáticamente al ejecutar el notebook `ModeloManipulacion.ipynb`.

Para cargar los embeddings:
```python
import numpy as np

embeddings = np.load("data/processed/embeddings/dataset_manipulacion_embeddings.npy")
frases = np.load("data/processed/embeddings/dataset_manipulacion_frases.npy", allow_pickle=True)
etiquetas = np.load("data/processed/embeddings/dataset_manipulacion_etiquetas.npy", allow_pickle=True)
```

## Nota

Estos archivos no se incluyen en Git debido a su tamaño. Ver `.gitignore` para más detalles.

