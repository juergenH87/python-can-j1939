from j1939 import DtcLamp


def test_encode_preserves_partial_lamp_settings():
    settings = {'pl': DtcLamp.ON, 'mil': None, 'awl': 99}
    original = settings.copy()
    assert DtcLamp().get_data(settings) == [1, 255]
    assert settings == original
