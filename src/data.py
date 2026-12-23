import numpy as np


def preparar(imagenes):
    """De (m, 28, 28) a (784, m), con valores entre 0 y 1."""
    m = imagenes.shape[0]            # cuántas imágenes
    X = imagenes.reshape(m, 784)     # una fila por imagen
    X = X.T                          # una columna por imagen
    X = X / 255.0                    # de 0-255 a 0-1
    return X


def one_hot(etiquetas):
    """De (m,) a (10, m), con un solo 1 por columna."""
    Y = np.eye(10)[etiquetas]        # una fila por etiqueta
    Y = Y.T                          # una columna por imagen
    return Y


def cargar_datos():
    data = np.load("data/mnist.npz")
    x = data["x_train"]
    y = data["y_train"]

    # mezclar las posiciones (42 = siempre la misma mezcla)
    rng = np.random.default_rng(42)
    p = rng.permutation(60000)
    idx_train = p[:50000]
    idx_val = p[50000:]

    X_train = preparar(x[idx_train])
    Y_train = one_hot(y[idx_train])
    X_val = preparar(x[idx_val])
    Y_val = one_hot(y[idx_val])
    X_test = preparar(data["x_test"])
    Y_test = one_hot(data["y_test"])

    return X_train, Y_train, X_val, Y_val, X_test, Y_test


# esto corre solo si ejecutás este archivo, para probarlo
if __name__ == "__main__":
    for arreglo in cargar_datos():
        print(arreglo.shape)