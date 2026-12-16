import mimetypes
import os
import sys
import unittest
from pathlib import Path

from flask import *
from flask_autoindex import *

from .blueprinttest import make_blueprint

browse_root = os.path.abspath(os.path.dirname(__file__))

b = lambda s: bytes(s, 'ascii')


class RootDirectoryTestCase(unittest.TestCase):

    def setUp(self):
        self.rootdir = RootDirectory(browse_root)

    def test_root_dir(self):
        assert isinstance(self.rootdir, RootDirectory)
        assert self.rootdir.path == '.'
        assert os.path.samefile(self.rootdir.abspath, browse_root)
        assert os.path.isdir(self.rootdir.abspath)

    def test_init(self):
        assert isinstance(Directory(browse_root), RootDirectory)
        assert isinstance(Directory('.', self.rootdir), RootDirectory)
        assert isinstance(Entry(browse_root), RootDirectory)
        assert isinstance(Entry('.', self.rootdir), RootDirectory)

    def test_same_object(self):
        assert self.rootdir is RootDirectory(browse_root)
        assert self.rootdir is Directory(browse_root)
        assert self.rootdir is Directory('.', self.rootdir)
        assert self.rootdir is Entry(browse_root)
        assert self.rootdir is Entry('.', self.rootdir)
        assert RootDirectory(browse_root) is Directory(browse_root)
        assert RootDirectory(browse_root) is Entry('.', self.rootdir)
        assert Entry(browse_root) is Directory('.', self.rootdir)

    def test_get_child_file(self):
        file = self.rootdir.get_child('__init__.py')
        assert isinstance(file, File)
        assert file.ext == 'py'
        assert file.path == '__init__.py'
        assert file.rootdir is self.rootdir

    def test_get_child_dir(self):
        dir = self.rootdir.get_child('static')
        assert isinstance(dir, Directory)
        assert dir.path == 'static'
        assert dir.rootdir is self.rootdir

    def test_missing_entry_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            Entry('^_^', self.rootdir)
        with self.assertRaises(FileNotFoundError):
            self.rootdir.get_child('^_^')

    def test_contain(self):
        assert 'static' in self.rootdir
        assert '__init__.py' in self.rootdir
        assert Entry('static', self.rootdir) in self.rootdir
        assert Entry('__init__.py', self.rootdir) in self.rootdir
        assert '^_^' not in self.rootdir


class DirectoryTestCase(unittest.TestCase):

    def setUp(self):
        self.rootdir = RootDirectory(browse_root)
        self.static = Directory('static', self.rootdir)

    def test_explore_sorts_by_name(self):
        names = [ent.name for ent in self.static.explore()][1:]
        names_desc = [ent.name for ent in self.static.explore(order=-1)][1:]
        assert names == sorted(names)
        assert names_desc == sorted(names, reverse=True)

    def test_explore_lists_directories_first(self):
        entries = list(self.rootdir.explore())
        is_dir = [isinstance(ent, Directory) for ent in entries]
        assert is_dir == sorted(is_dir, reverse=True)
        assert True in is_dir and False in is_dir

    def test_dir(self):
        assert isinstance(self.static, Directory)
        assert self.static.path == 'static'
        assert os.path.samefile(self.static.abspath,
                                os.path.join(browse_root, 'static'))
        assert os.path.isdir(self.static.abspath)

    def test_init(self):
        assert isinstance(Directory('static', self.rootdir), Directory)
        assert isinstance(Entry('static', self.rootdir), Directory)

    def test_same_object(self):
        assert self.static is Directory('static', self.rootdir)
        assert self.static is Entry('static', self.rootdir)
        assert Directory('static', self.rootdir) is \
               Entry('static', self.rootdir)
        assert self.static.parent is self.rootdir

    def test_get_child_file(self):
        file = self.static.get_child('test.txt')
        assert isinstance(file, File)
        assert file.ext == 'txt'
        assert Path(file.path) == Path('static/test.txt')
        assert file.rootdir is self.rootdir

    def test_contain(self):
        assert 'test.py' in self.static
        assert Entry('static/test.py', self.rootdir) in self.static
        assert '^_^' not in self.static


class FileTestCase(unittest.TestCase):

    def setUp(self):
        self.rootdir = RootDirectory(browse_root)
        self.itself = File('__init__.py', self.rootdir)

    def test_file(self):
        assert isinstance(self.itself, File)
        assert self.itself.path == '__init__.py'
        assert os.path.samefile(self.itself.abspath,
                                os.path.join(browse_root, '__init__.py'))
        assert os.path.isfile(self.itself.abspath)

    def test_init(self):
        assert isinstance(File('__init__.py', self.rootdir), File)
        assert isinstance(Entry('__init__.py', self.rootdir), File)
        assert isinstance(File('static/test.txt', self.rootdir), File)
        assert isinstance(Entry('static/test.txt', self.rootdir), File)

    def test_same_object(self):
        assert self.itself is File('__init__.py', self.rootdir)
        assert self.itself is Entry('__init__.py', self.rootdir)
        assert File('__init__.py', self.rootdir) is \
               Entry('__init__.py', self.rootdir)

    def test_properties(self):
        with open(__file__) as f:
            source = ''.join(f.readlines())
        assert self.itself.data.strip() == source.strip()
        # assert self.itself.size == len(source)
        assert self.itself.ext == 'py'
        assert self.itself.mimetype == mimetypes.guess_type(__file__)

    def test_parent_without_rootdir_is_none(self):
        assert File(os.path.join(browse_root, '__init__.py')).parent is None

    def test_package_ships_type_information(self):
        import importlib.resources
        assert importlib.resources.files('flask_autoindex').joinpath('py.typed').is_file()

    def test_guess_icon_outside_request_returns_icon_name(self):
        assert self.itself.guess_icon() == 'page_white_python.png'
        assert self.rootdir.get_child('static').guess_icon() == 'folder.png'
        assert self.rootdir.guess_icon() == 'server.png'


class ApplicationTestCase(unittest.TestCase):

    def setUp(self):
        self.app = Flask(__name__)
        self.app2 = Flask(__name__)
        self.idx = AutoIndex(self.app, browse_root, add_url_rules=True)
        self.idx2 = AutoIndex(self.app2, browse_root,
                              silk_options={'silk_path': '/myicons'})
        @self.app2.route('/')
        @self.app2.route('/<path:path>')
        def autoindex_test(path='.'):
            return self.idx2.render_autoindex(path, browse_root)

    def get(self, path):
        return self.app.test_client().get(path)

    def get2(self, path):
        self.app2.config['TESTING'] = True
        return self.app2.test_client().get(path)

    def test_css(self):
        for get in [self.get, self.get2]:
            rv = get('/__autoindex__/autoindex.css')
            assert 200 == rv.status_code

    def test_icon(self):
        rv = self.get('/__icons__/page_white.png')
        rv2 = self.get2('/myicons/page_white.png')
        assert 294 == len(rv.data)
        assert rv.data == rv2.data

    def test_autoindex(self):

        assert b('__init__.py') in self.get('/').data
        assert b('__init__.py') in self.get2('/').data

    def test_own_static_file(self):
        rv = self.get('/static/helloworld.txt')
        assert b('Hello, world!') == rv.data.strip()

    def test_own_page(self):
        @self.app.route('/test')
        def sublee():
            return 'foo bar foo bar', 200
        @self.app2.route('/test')
        def sublee():
            return 'foo bar foo bar', 200
        for get in [self.get, self.get2]:
            rv = get('/test')
            assert b('foo bar foo bar') == rv.data.strip()

    def test_builtin_icon_rule(self):
        testset = {'7z': 'page_white_zip.png',
                   'avi': 'film.png',
                   'cer': 'key.png',
                   'html': 'page_white_code.png',
                   'iso': 'cd.png',
                   'rss': 'feed.png'}
        with self.app.test_request_context():
            for ext, icon in testset.items():
                file = self.idx.rootdir.get_child('static/test.' + ext)
                assert file.guess_icon().endswith(icon)

    def test_custom_icon_rule(self):
        with self.app.test_request_context():
            file = self.idx.rootdir.get_child('__init__.py')
            original_icon_url = file.guess_icon()
            self.idx.add_icon_rule('table.png', ext='py')
            customized_icon_url = file.guess_icon()
            assert original_icon_url.endswith('page_white_python.png')
            assert customized_icon_url.endswith('table.png')

    def test_parent_of_root(self):
        with self.app.test_request_context():
            assert self.get('.').status_code == 200
            assert self.get('..').status_code == 403
            assert self.get('../..').status_code == 403


class SubdomainTestCase(unittest.TestCase):

    def setUp(self):
        bp = make_blueprint()
        app = Flask(__name__, subdomain_matching=True)
        app.config['SERVER_NAME'] = 'example.org'
        AutoIndex(bp, browse_root)
        app.register_blueprint(bp, subdomain='test')
        self.app = app

    def get(self, path):
        return self.app.test_client().get(path, base_url='http://test.example.org/')

    def get_main_domain(self, path):
        return self.app.test_client().get(path)

    def test_css(self):
        page = self.get('/').data
        assert b('http://example.org/__autoindex__/autoindex.css') in page
        rv = self.get_main_domain('/__autoindex__/autoindex.css')
        assert 200 == rv.status_code, 'could not found preloaded css file.'

    def test_icon(self):
        rv = self.get('/__icons__/page_white.png')
        assert 294 == len(rv.data), 'could not found preloaded icon file.'

    def test_browse(self):
        rv = self.get('/')
        assert b('Index of .') in rv.data
        assert b('__init__.py') in rv.data

    def test_own_static_file(self):
        rv = self.get_main_domain('/static/helloworld.txt')
        assert b('Hello, world!') == rv.data.strip()


class WithoutSubdomainTestCase(unittest.TestCase):

    def setUp(self):
        bp = make_blueprint()
        app = Flask(__name__)
        AutoIndex(bp, browse_root)
        app.register_blueprint(bp)
        self.app = app

    def get(self, path):
        return self.app.test_client().get(path)

    def test_css(self):
        rv = self.get('/__autoindex__/autoindex.css')
        assert 200 == rv.status_code, 'could not found preloaded css file.'

    def test_icon(self):
        rv = self.get('/__icons__/page_white.png')
        assert 294 == len(rv.data), 'could not found preloaded icon file.'

    def test_browse(self):
        rv = self.get('/')
        assert b('Index of .') in rv.data
        assert b('__init__.py') in rv.data

class SortTestCase(unittest.TestCase):

    def setUp(self):
        self.app = Flask(__name__)
        self.idx = AutoIndex(self.app, browse_root)
        
        @self.app.route('/desc')        
        def autoindex_test_desc(path='.'):
            return self.idx.render_autoindex(path, sort_by='-modified')
        
        @self.app.route('/asc')        
        def autoindex_test_asc(path='.'):
            return self.idx.render_autoindex(path, sort_by='modified')
    

    def get(self, path):
        return self.app.test_client().get(path)

    def test_sort(self):
        desc = self.get('/desc')
        asc = self.get('/asc')
        assert len(asc.data) != len(desc.data)


def suite():
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    for case in (RootDirectoryTestCase, DirectoryTestCase, FileTestCase, ApplicationTestCase, SortTestCase,
                 SubdomainTestCase, WithoutSubdomainTestCase):
        suite.addTest(loader.loadTestsFromTestCase(case))
    return suite


if __name__ == '__main__':
    unittest.main(defaultTest='suite')
