import pytest
from flask import Blueprint, Flask

from flask_autoindex import AutoIndex


@pytest.fixture
def roots(tmp_path):
    for name in ('first', 'second'):
        (tmp_path / name).mkdir()
        (tmp_path / name / f'{name}.txt').write_text(name)
    return tmp_path


@pytest.fixture
def app(roots):
    """The app from issue #25: one index per directory, each on its own route."""
    app = Flask(__name__)
    first = AutoIndex(app, str(roots / 'first'), add_url_rules=False)
    second = AutoIndex(app, str(roots / 'second'), add_url_rules=False)

    @app.route('/first')
    @app.route('/first/<path:path>')
    def first_index(path='.'):
        return first.render_autoindex(path, endpoint='.first_index')

    @app.route('/second')
    @app.route('/second/<path:path>')
    def second_index(path='.'):
        return second.render_autoindex(path, endpoint='.second_index')

    return app


def test_each_index_lists_its_own_directory(app):
    client = app.test_client()
    first = client.get('/first').data
    second = client.get('/second').data
    assert b'first.txt' in first and b'second.txt' not in first
    assert b'second.txt' in second and b'first.txt' not in second
    assert b'href="/first/' in first
    assert b'href="/second/' in second


def test_each_index_serves_its_own_files(app):
    client = app.test_client()
    assert client.get('/first/first.txt').data == b'first'
    assert client.get('/second/second.txt').data == b'second'
    assert client.get('/first/second.txt').status_code == 404


def test_indexes_share_the_icons(app):
    client = app.test_client()
    assert b'/__icons__/page_white_text.png' in client.get('/first').data
    assert b'/__icons__/page_white_text.png' in client.get('/second').data
    assert client.get('/__icons__/page_white.png').status_code == 200


def test_several_indexes_on_one_blueprint(roots):
    bp = Blueprint('files', __name__)
    first = AutoIndex(bp, str(roots / 'first'), add_url_rules=False)
    second = AutoIndex(bp, str(roots / 'second'), add_url_rules=False)
    bp.add_url_rule('/first', 'first', lambda: first.render_autoindex('.', endpoint='.first'))
    bp.add_url_rule('/second', 'second', lambda: second.render_autoindex('.', endpoint='.second'))
    app = Flask(__name__)
    app.register_blueprint(bp, url_prefix='/files')
    client = app.test_client()
    assert b'first.txt' in client.get('/files/first').data
    assert b'second.txt' in client.get('/files/second').data
    assert client.get('/files/__icons__/page_white.png').status_code == 200


def test_silk_options_are_not_changed(roots):
    silk_options = {}
    AutoIndex(Flask(__name__), str(roots), silk_options=silk_options)
    assert silk_options == {}
