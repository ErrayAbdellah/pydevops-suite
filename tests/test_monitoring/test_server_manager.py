# tests/test_monitoring/test_server_manager.py

import pytest
from pydevops.monitoring.server_manager import Server, WebServer, DatabaseServer
from pydevops.core.exceptions import MonitoringError

def test_server_creation(web_server_fixture):
    """
    Test 1: Vérifie si la création d'un serveur fonctionne correctement.
    Utilise la fixture pour obtenir un objet WebServer.
    """
    assert web_server_fixture.name == "TestWebServer"
    assert web_server_fixture.ip == "192.168.1.10"
    assert web_server_fixture.is_active is False

def test_server_creation_invalid_ip():
    """
    Test 2: Vérifie si une erreur (MonitoringError) est levée
    quand on essaie de créer un serveur avec une IP vide.
    """
    with pytest.raises(MonitoringError) as excinfo:
        WebServer(name="BadServer", ip="", environment="testing")
    assert "L'adresse IP ne peut pas être vide" in str(excinfo.value)

def test_add_service(web_server_fixture):
    """
    Test 3: Vérifie si l'ajout d'un service fonctionne.
    """
    web_server_fixture.add_service("nginx")
    assert "nginx" in web_server_fixture._services


def test_ping_success(mocker, web_server_fixture):
    """
    Test 4: Simule un ping réussi en utilisant le mocking.
    On ne va PAS vraiment faire un ping.
    """
    mocker.patch('os.system', return_value=0)
    
    assert web_server_fixture.ping() is True
    assert web_server_fixture.is_active is True

def test_ping_failure(mocker, web_server_fixture):
    """
    Test 5: Simule un ping échoué en utilisant le mocking.
    """
    mocker.patch('os.system', return_value=1)
    
    assert web_server_fixture.ping() is False
    assert web_server_fixture.is_active is False


def test_deploy_methods(capsys):
    """
    Test 6: Vérifie que chaque type de serveur appelle sa propre méthode deploy().
    `capsys` est une fixture pytest qui capture ce qui est affiché (print).
    """
    web_server = WebServer("web1", "1.1.1.1", "prod")
    db_server = DatabaseServer("db1", "2.2.2.2", "prod")

    web_server.deploy()
    captured = capsys.readouterr()
    assert "Nginx/Apache" in captured.out
    
    db_server.deploy()
    captured = capsys.readouterr()
    assert "PostgreSQL/MySQL" in captured.out