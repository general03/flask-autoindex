[![CI](https://github.com/general03/flask-autoindex/actions/workflows/ci.yml/badge.svg)](https://github.com/general03/flask-autoindex/actions/workflows/ci.yml)
[![PyPI version](https://badge.fury.io/py/Flask-AutoIndex.svg)](https://badge.fury.io/py/Flask-AutoIndex)
[![Python versions](https://img.shields.io/pypi/pyversions/Flask-AutoIndex)](https://pypi.org/project/Flask-AutoIndex/)
[![Coverage](https://raw.githubusercontent.com/general03/flask-autoindex/python-coverage-comment-action-data/badge.svg)](https://github.com/general03/flask-autoindex/tree/python-coverage-comment-action-data)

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
pip install . pytest pytest-cov
pytest --cov
```

`--cov` prints the test coverage of `flask_autoindex`, with the lines that no test runs.