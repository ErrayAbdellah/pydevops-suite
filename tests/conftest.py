# tests/conftest.py

import pytest
from pydevops.monitoring.server_manager import WebServer

@pytest.fixture
def web_server_fixture():
    """
    Fixture qui crée une instance de WebServer réutilisable pour les tests.
    """
    return WebServer(name="TestWebServer", ip="192.168.1.10", environment="testing")