# Changelog

<!-- version list -->

## v0.7.1 (2026-12-16)

### Bug Fixes

- #25 multiple paths for silk
  ([`083070c`](https://github.com/general03/flask-autoindex/commit/083070c16eb158e80b886c65d7f5dc9964eacced))

### Build System

- Add python 3.15 checks
  ([`fc91406`](https://github.com/general03/flask-autoindex/commit/fc91406cea0717528ddeceafd3439dfbf6665623))

- Move packaging to pyproject.toml
  ([`c488525`](https://github.com/general03/flask-autoindex/commit/c48852542642bc26931f17fe5a61a169891aeb87))

### Chores

- Add ruff formater
  ([`29ac8b0`](https://github.com/general03/flask-autoindex/commit/29ac8b03f2aacc8646987b3ba4789db32926d294))

### Continuous Integration

- Add uv specific version
  ([`7040590`](https://github.com/general03/flask-autoindex/commit/7040590ccec82c6be77c21718d141adf398f95ac))

- Run semantic-release without Docker
  ([`6de5d35`](https://github.com/general03/flask-autoindex/commit/6de5d35a3c7d4cbf5cfb251bdeef8ff0f8b2c84d))

- Update test with minimal deps
  ([`391e994`](https://github.com/general03/flask-autoindex/commit/391e9949f39f618a7c53980f347d80a49cb83d71))

### Refactoring

- Move imports
  ([`b3e4be4`](https://github.com/general03/flask-autoindex/commit/b3e4be48696a36e15f23b0e97c92b4ded47ad773))

- Order tests in several files
  ([`f218a30`](https://github.com/general03/flask-autoindex/commit/f218a30b805a89fe73c701ad77b69325c3ea2705))


## v0.7.0 (2026-12-15)

### Chores

- #70 remove .eggs directory
  ([`d8ed801`](https://github.com/general03/flask-autoindex/commit/d8ed8015377502f2ebe5fcd6be5447074b5b8433))

### Documentation

- #69 fix link to GitHub repository
  ([`f3b4363`](https://github.com/general03/flask-autoindex/commit/f3b436391b55625e64d341c59b909f34cc3da153))

### Features

- #77 drop Python 3.10 support
  ([`51cb79d`](https://github.com/general03/flask-autoindex/commit/51cb79d857c812349c32508a9d03d856b7869da8))


## v0.6.7 (2026-12-15)

### Bug Fixes

- #67 restore Entry metaclass and sorting, support Flask 3
  ([`4335500`](https://github.com/general03/flask-autoindex/commit/43355008823cb18faff32ca53a32893d655d0c07))

### Continuous Integration

- Release automatically with python-semantic-release
  ([`db0ed3a`](https://github.com/general03/flask-autoindex/commit/db0ed3a7c3d00b18a9e3120417b64c49b63c9aea))

- Release to PyPI from GitHub Actions and bump to 0.6.7
  ([`5f9904a`](https://github.com/general03/flask-autoindex/commit/5f9904add77b3cfd2ddbce00c416ac45386496c6))


# Version 0.6.6

- #29 Hide milisecond in Last modified column
- Update the doc : FAI is no more supported on python 3.5 because the Flask dependancy (use f-string)

# Version 0.6.5

- Update the dependency from werkzeug (thanks to @jardon)
