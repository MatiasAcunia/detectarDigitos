from src.network import parameter_count


def test_parameter_count():
    assert parameter_count() == 13002
