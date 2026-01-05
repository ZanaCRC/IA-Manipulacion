# Modelos del Proyecto

Esta carpeta contiene todos los modelos entrenados y archivos relacionados.

## Estructura

```
models/
├── modelo_manipulacion/    # Modelo BERT entrenado para detección de manipulación
│   ├── config.json
│   ├── model.safetensors
│   ├── tokenizer.json
│   ├── tokenizer_config.json
│   ├── special_tokens_map.json
│   └── vocab.txt
│
├── results/                # Resultados del entrenamiento
│   └── [checkpoints y métricas]
│
└── logs/                   # Logs del entrenamiento
    └── [archivos de log]
```

## Modelo de Manipulación

El modelo `modelo_manipulacion` es un BERT fine-tuneado en español (`dccuchile/bert-base-spanish-wwm-cased`) entrenado para clasificar frases como:
- `0`: No manipulación
- `1`: Manipulación

### Uso

```python
from transformers import AutoModelForSequenceClassification, AutoTokenizer, pipeline

model = AutoModelForSequenceClassification.from_pretrained("models/modelo_manipulacion")
tokenizer = AutoTokenizer.from_pretrained("models/modelo_manipulacion")

clasificador = pipeline("text-classification", model=model, tokenizer=tokenizer, top_k=None)
resultado = clasificador("Tu frase aquí")
```

## Nota

Los archivos de modelo (`.safetensors`) no se incluyen en Git debido a su tamaño. Ver `.gitignore` para más detalles.

Para usar el modelo, necesitas:
1. Entrenarlo ejecutando el notebook `ModeloManipulacion.ipynb`, o
2. Descargarlo desde un repositorio externo (si está disponible)

