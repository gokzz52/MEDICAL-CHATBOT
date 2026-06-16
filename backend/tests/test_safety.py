from app.services.safety import is_emergency_query


def test_emergency_query_is_detected():
    assert is_emergency_query("I have chest pain and cannot breathe")


def test_normal_query_is_not_emergency():
    assert not is_emergency_query("What is hypertension?")

