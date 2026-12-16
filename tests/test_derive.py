def test_path():
    from path_resolver.derive import path
    assert path(36) == "m/44'/60'/0'/0/36"
