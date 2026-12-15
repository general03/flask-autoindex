[![CI](https://github.com/general03/flask-autoindex/actions/workflows/ci.yml/badge.svg)](https://github.com/general03/flask-autoindex/actions/workflows/ci.yml)
[![PyPI version](https://badge.fury.io/py/Flask-AutoIndex.svg)](https://badge.fury.io/py/Flask-AutoIndex)

A mod_autoindex for Flask

## Requirements

* Flask
* Python >= 3.10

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

Bump the version in `setup.py`, `flask_autoindex/__init__.py` and `docs/conf.py`, update `CHANGELOG.md`, then push a
matching tag: `git tag v0.6.7 && git push origin v0.6.7`. GitHub Actions runs the tests and publishes to PyPI.