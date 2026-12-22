# detectarDigitos

Proyecto educativo de reconocimiento de dígitos manuscritos con MNIST y NumPy.

Arquitectura: 784 → 16 → 16 → 10. 12.960 pesos y 42 sesgos.

## Inicio (Windows)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest
```

## Etapas

1. Cargar MNIST y normalizar píxeles.
2. Implementar inicialización y propagación hacia adelante.
3. Implementar pérdida, gradientes y backpropagation.
4. Entrenar y evaluar sobre datos no utilizados en entrenamiento.
5. Guardar parámetros y predecir imágenes nuevas.

La estructura inicial no contiene un modelo entrenado. Consultar `docs/learning.md`.
