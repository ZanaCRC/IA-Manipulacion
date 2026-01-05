--

# Modelo de Manipulación – Fine-tuning BERT en Español

Este proyecto consiste en el **entrenamiento (fine-tuning) de un modelo BERT en español** para una tarea de clasificación binaria relacionada con manipulación textual y la **extracción de embeddings semánticos** a partir del modelo entrenado, con el objetivo de **visualizarlos en TensorFlow Embedding Projector**.

El foco del proyecto **no es el despliegue**, sino el análisis y visualización de embeddings generados por un modelo fine-tuned.

---

## 🧠 Modelo utilizado

* **Base model**: `dccuchile/bert-base-spanish-wwm-cased`
* **Arquitectura**: `BertForSequenceClassification`
* **Fine-tuning**: clasificación binaria (`num_labels = 2`)
* **Embeddings**: extraídos desde el encoder del modelo entrenado (no desde los logits)

---

## 📂 Estructura del proyecto

```
.
├── notebooks/
│   └── ModeloManipulacion.ipynb
│
├── data/
│   └── dataset.tsv          # Dataset ligero (versionado)
│
├── embeddings/              # (ignorado por git)
│   └── embeddings.tsv       # Embeddings finales para Projector
│
├── models/
│   └── modelo_manipulacion/ # Modelo entrenado (ignorado por git)
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Requisitos

### Python

* **Python 3.12 recomendado**

  * Python 3.13 **no es compatible con CUDA en PyTorch**
  * Python 3.12 funciona correctamente con CPU y GPU

### Dependencias principales

```txt
ipykernel
transformers
datasets
torch>=2.6.0
accelerate>=0.26.0
scikit-learn
matplotlib
```

> ⚠️ CUDA **no se define en `requirements.txt`**
> La versión GPU de PyTorch se instala manualmente (ver abajo).

---

## 🚀 Instalación

### 1. Crear entorno virtual (Windows)

```bash
py -3.12 -m venv venv
venv\Scripts\activate
```

### 2. Instalar dependencias base

```bash
pip install -r requirements.txt
```

### 3. (Opcional) Instalar PyTorch con CUDA

Ejemplo para CUDA 12.1:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

Verifica GPU:

```python
import torch
print(torch.cuda.is_available())
```

---

## 📘 Flujo del cuaderno (`ModeloManipulacion.ipynb`)

1. **Carga del dataset**
2. **Tokenización con `AutoTokenizer`**
3. **Fine-tuning del modelo con `Trainer`**
4. **Guardado del modelo entrenado**
5. **Recarga del modelo**
6. **Extracción de embeddings desde el encoder**
7. **Exportación a `.tsv`**
8. **Visualización externa en TensorFlow Projector**

---

## 📊 Embeddings

* Los embeddings se generan **a partir del modelo entrenado**, no del modelo base.
* Se exportan en formato:

  * `embeddings.tsv`
  * (opcional) archivo de metadata para etiquetas
* El formato es compatible con:

  * [https://projector.tensorflow.org/](https://projector.tensorflow.org/)

Los archivos `.npy` pueden generarse como intermediarios, pero **no son necesarios** y no forman parte del output final.

---

## 🧹 Control de versiones

* ❌ Modelos entrenados **no se versionan**
* ❌ Embeddings grandes **no se versionan**
* ✅ Dataset ligero **sí se versiona**
* `.gitignore` está ajustado para evitar archivos pesados y redundantes

---

## 🔐 Nota sobre seguridad (PyTorch)

Este proyecto requiere:

```txt
torch >= 2.6.0
```

Debido a una vulnerabilidad crítica en `torch.load` reportada en CVE-2025-32434.
Versiones anteriores **fallan durante el entrenamiento** con `Trainer`.

---

## 📌 Objetivo final

* Analizar cómo cambia el espacio semántico tras el fine-tuning
* Visualizar embeddings de frases manipulativas vs no manipulativas
* Usar el modelo **como herramienta de análisis**, no como producto final

---

## 📎 Licencia

Uso académico / educativo.

---
