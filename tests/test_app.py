from app.main import calculate_average


def test_calculate_average():
    assert calculate_average([80, 90, 100]) == 90.0
    assert calculate_average([]) == 0
