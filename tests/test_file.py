import mimetypes
import os

import pytest

from flask_autoindex import Entry, File


@pytest.fixture
def itself(rootdir):
    return File('__init__.py', rootdir)


def test_file(itself, browse_root):
    assert isinstance(itself, File)
    assert itself.path == '__init__.py'
    assert os.path.samefile(itself.abspath, os.path.join(browse_root, '__init__.py'))
    assert os.path.isfile(itself.abspath)


def test_init(rootdir):
    assert isinstance(File('__init__.py', rootdir), File)
    assert isinstance(Entry('__init__.py', rootdir), File)
    assert isinstance(File('static/test.txt', rootdir), File)
    assert isinstance(Entry('static/test.txt', rootdir), File)


def test_same_object(itself, rootdir):
    assert itself is File('__init__.py', rootdir)
    assert itself is Entry('__init__.py', rootdir)
    assert File('__init__.py', rootdir) is Entry('__init__.py', rootdir)


def test_properties(rootdir):
    hello = File('static/helloworld.txt', rootdir)
    assert hello.data == 'Hello, world!\n'
    assert hello.size == len(b'Hello, world!\n')
    assert hello.ext == 'txt'
    assert hello.mimetype == mimetypes.guess_type(hello.abspath)
