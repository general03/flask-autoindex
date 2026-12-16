[![CI](https://github.com/general03/flask-autoindex/actions/workflows/ci.yml/badge.svg)](https://github.com/general03/flask-autoindex/actions/workflows/ci.yml)
[![PyPI version](https://badge.fury.io/py/Flask-AutoIndex.svg)](https://badge.fury.io/py/Flask-AutoIndex)
[![Python versions](https://img.shields.io/pypi/pyversions/Flask-AutoIndex)](https://pypi.org/project/Flask-AutoIndex/)

A mod_autoindex for Flask

## Requirements

* Flask >= 2.0
* Python >= 3.11

## Install

```
pip install Flask-AutoIndex
```

## Usage

```
import os.path
from flask import Flask
from flask_autoindex import AutoIndex

app = Flask(__name__)
AutoIndex(app, browse_root=os.path.curdir)

if __name__ == '__main__':
    app.run()
```

`flask run`

## Test

```
pip install . pytest
pytest tests/__init__.py
```

## Release

Releases are automatic. On each merge into `master`, [python-semantic-release](https://python-semantic-release.readthedocs.io/)
reads the commit messages ([Conventional Commits](https://www.conventionalcommits.org/)) since the last tag:

* `fix:` or `perf:` releases a patch version, `feat:` a minor version, `BREAKING CHANGE:` a major version;
* other types (`ci:`, `docs:`, `test:`, `build:`, `chore:`, ...) release nothing.

It then updates the version and `CHANGELOG.md`, tags the commit, publishes to PyPI and creates the GitHub release.
With a squash merge, the PR title is the commit message, so it must follow the same rules.
