from src.config import CONFIG

def test_config_is_dict():
    assert isinstance(CONFIG, dict)

def test_config_has_expected_keys():
    assert "default_source" in CONFIG
    assert "log_level" in CONFIG

def test_default_values():
    assert CONFIG.get("default_source") == "offline"
    assert CONFIG.get("log_level") == "INFO"