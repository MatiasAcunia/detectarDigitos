"""Red neuronal: implementar progresivamente durante el estudio."""

LAYER_SIZES = (784, 16, 16, 10)


def parameter_count(sizes=LAYER_SIZES):
    return sum((inputs + 1) * outputs for inputs, outputs in zip(sizes, sizes[1:]))


# TODO: inicialización, forward, loss, backward y actualización.
