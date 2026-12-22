# Guía de implementación

- MNIST: imágenes 28×28, etiquetas 0–9. Separar entrenamiento, validación y test antes de ajustar hiperparámetros.
- Representar cada capa como W de forma (salidas, entradas) y b de forma (salidas,).
- Forward: z = W @ x + b; ReLU en capas ocultas; softmax estable en salida.
- Pérdida: entropía cruzada.
- Backpropagation: derivar gradientes, verificar con diferencias finitas y actualizar con descenso de gradiente.
- Evaluar accuracy, matriz de confusión y ejemplos incorrectos. No ajustar usando el test final.
- Guardar pesos y sesgos en NPZ.

Objetivo educativo: implementar el mecanismo de aprendizaje sin autograd. No se promete una precisión antes de medirla.
