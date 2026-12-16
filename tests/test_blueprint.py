import pytest
from flask import Blueprint, Flask

from flask_autoindex import AutoIndex


@pytest.fixture
def blueprint(browse_root):
    bp = Blueprint('test', __name__)
    AutoIndex(bp, browse_root)
    return bp


@pytest.fixture
def subdomain_app(blueprint):
    app = Flask(__name__, subdomain_matching=True)
    app.config['SERVER_NAME'] = 'example.org'
    app.register_blueprint(blueprint, subdomain='test')
    return app


@pytest.fixture
def subdomain_client(subdomain_app):
    client = subdomain_app.test_client()
    return lambda path: client.get(path, base_url='http://test.example.org/')


@pytest.fixture
def client(blueprint):
    app = Flask(__name__)
    app.register_blueprint(blueprint)
    return app.test_client()


def test_subdomain_css(subdomain_app, subdomain_client):
    assert b'http://example.org/__autoindex__/autoindex.css' in subdomain_client('/').data
    assert subdomain_app.test_client().get('/__autoindex__/autoindex.css').status_code == 200


def test_subdomain_icon(subdomain_client):
    assert len(subdomain_client('/__icons__/page_white.png').data) == 294


def test_subdomain_browse(subdomain_client):
    rv = subdomain_client('/')
    assert b'Index of .' in rv.data
    assert b'__init__.py' in rv.data


def test_subdomain_own_static_file(subdomain_app):
    assert subdomain_app.test_client().get('/static/helloworld.txt').data.strip() == b'Hello, world!'


def test_css(client):
    assert client.get('/__autoindex__/autoindex.css').status_code == 200


def test_icon(client):
    assert len(client.get('/__icons__/page_white.png').data) == 294


def test_browse(client):
    rv = client.get('/')
    assert b'Index of .' in rv.data
    assert b'__init__.py' in rv.data
