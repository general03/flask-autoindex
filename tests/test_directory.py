import os
from pathlib import Path

import pytest

from flask_autoindex import Directory, Entry, File


@pytest.fixture
def static(rootdir):
    return Directory('static', rootdir)


def test_explore_sorts_by_name(static):
    names = [ent.name for ent in static.explore()][1:]
    names_desc = [ent.name for ent in static.explore(order=-1)][1:]
    assert names == sorted(names)
    assert names_desc == sorted(names, reverse=True)


def test_explore_lists_directories_first(rootdir):
    is_dir = [isinstance(ent, Directory) for ent in rootdir.explore()]
    assert is_dir == sorted(is_dir, reverse=True)
    assert True in is_dir and False in is_dir


def test_dir(static, browse_root):
    assert isinstance(static, Directory)
    assert static.path == 'static'
    assert os.path.samefile(static.abspath, os.path.join(browse_root, 'static'))
    assert os.path.isdir(static.abspath)


def test_init(rootdir):
    assert isinstance(Directory('static', rootdir), Directory)
    assert isinstance(Entry('static', rootdir), Directory)


def test_same_object(static, rootdir):
    assert static is Directory('static', rootdir)
    assert static is Entry('static', rootdir)
    assert Directory('static', rootdir) is Entry('static', rootdir)
    assert static.parent is rootdir


def test_get_child_file(static, rootdir):
    file = static.get_child('test.txt')
    assert isinstance(file, File)
    assert file.ext == 'txt'
    assert Path(file.path) == Path('static/test.txt')
    assert file.rootdir is rootdir


def test_contain(static, rootdir):
    assert 'test.py' in static
    assert Entry('static/test.py', rootdir) in static
    assert '^_^' not in static
