import os

import pytest

from flask_autoindex import Directory, Entry, File, RootDirectory


def test_root_dir(rootdir, browse_root):
    assert isinstance(rootdir, RootDirectory)
    assert rootdir.path == '.'
    assert os.path.samefile(rootdir.abspath, browse_root)
    assert os.path.isdir(rootdir.abspath)


def test_init(rootdir, browse_root):
    assert isinstance(Directory(browse_root), RootDirectory)
    assert isinstance(Directory('.', rootdir), RootDirectory)
    assert isinstance(Entry(browse_root), RootDirectory)
    assert isinstance(Entry('.', rootdir), RootDirectory)


def test_same_object(rootdir, browse_root):
    assert rootdir is RootDirectory(browse_root)
    assert rootdir is Directory(browse_root)
    assert rootdir is Directory('.', rootdir)
    assert rootdir is Entry(browse_root)
    assert rootdir is Entry('.', rootdir)
    assert RootDirectory(browse_root) is Directory(browse_root)
    assert RootDirectory(browse_root) is Entry('.', rootdir)
    assert Entry(browse_root) is Directory('.', rootdir)


def test_get_child_file(rootdir):
    file = rootdir.get_child('__init__.py')
    assert isinstance(file, File)
    assert file.ext == 'py'
    assert file.path == '__init__.py'
    assert file.rootdir is rootdir


def test_get_child_dir(rootdir):
    directory = rootdir.get_child('static')
    assert isinstance(directory, Directory)
    assert directory.path == 'static'
    assert directory.rootdir is rootdir


def test_missing_entry_raises_file_not_found(rootdir):
    with pytest.raises(FileNotFoundError):
        Entry('^_^', rootdir)
    with pytest.raises(FileNotFoundError):
        rootdir.get_child('^_^')


def test_contain(rootdir):
    assert 'static' in rootdir
    assert '__init__.py' in rootdir
    assert Entry('static', rootdir) in rootdir
    assert Entry('__init__.py', rootdir) in rootdir
    assert '^_^' not in rootdir
