import os

import pytest

from flask_autoindex import RootDirectory


@pytest.fixture
def browse_root():
    return os.path.dirname(os.path.abspath(__file__))


@pytest.fixture
def rootdir(browse_root):
    return RootDirectory(browse_root)
