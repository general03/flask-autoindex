import pytest
from flask import Flask

from flask_autoindex import AutoIndex


@pytest.fixture
def app():
    return Flask(__name__)


@pytest.fixture
def idx(app, browse_root):
    return AutoIndex(app, browse_root, add_url_rules=True)


@pytest.fixture
def client(app, idx):
    return app.test_client()


@pytest.fixture
def custom_app(browse_root):
    """An app that serves the index from its own route, with icons on another path."""
    app = Flask(__name__)
    app.config['TESTING'] = True
    idx = AutoIndex(app, browse_root, silk_options={'silk_path': '/myicons'})

    @app.route('/')
    @app.route('/<path:path>')
    def autoindex_test(path='.'):
        return idx.render_autoindex(path, browse_root)

    return app


@pytest.fixture
def custom_client(custom_app):
    return custom_app.test_client()


@pytest.fixture(params=['client', 'custom_client'])
def any_client(request):
    return request.getfixturevalue(request.param)


def test_css(any_client):
    assert any_client.get('/__autoindex__/autoindex.css').status_code == 200


def test_icon(client, custom_client):
    rv = client.get('/__icons__/page_white.png')
    assert len(rv.data) == 294
    assert rv.data == custom_client.get('/myicons/page_white.png').data


def test_autoindex(any_client):
    assert b'__init__.py' in any_client.get('/').data


def test_own_static_file(client):
    assert client.get('/static/helloworld.txt').data.strip() == b'Hello, world!'


def test_own_page(app, idx, custom_app):
    for flask_app in (app, custom_app):
        flask_app.add_url_rule('/test', 'sublee', lambda: ('foo bar foo bar', 200))
        assert flask_app.test_client().get('/test').data.strip() == b'foo bar foo bar'


def test_builtin_icon_rule(app, idx):
    testset = {
        '7z': 'page_white_zip.png',
        'avi': 'film.png',
        'cer': 'key.png',
        'html': 'page_white_code.png',
        'iso': 'cd.png',
        'rss': 'feed.png',
    }
    with app.test_request_context():
        for ext, icon in testset.items():
            assert idx.rootdir.get_child('static/test.' + ext).guess_icon().endswith(icon)


def test_custom_icon_rule(app, idx):
    with app.test_request_context():
        file = idx.rootdir.get_child('__init__.py')
        original_icon_url = file.guess_icon()
        idx.add_icon_rule('table.png', ext='py')
        assert original_icon_url.endswith('page_white_python.png')
        assert file.guess_icon().endswith('table.png')


def test_parent_of_root(client):
    assert client.get('.').status_code == 200
    assert client.get('..').status_code == 403
    assert client.get('../..').status_code == 403


def test_sort(app, idx):
    @app.route('/desc')
    def autoindex_test_desc():
        return idx.render_autoindex('.', sort_by='-modified')

    @app.route('/asc')
    def autoindex_test_asc():
        return idx.render_autoindex('.', sort_by='modified')

    client = app.test_client()
    assert len(client.get('/asc').data) != len(client.get('/desc').data)
