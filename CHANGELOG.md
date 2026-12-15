# Version 0.6.7

- Remove the `future` dependency: works on Python 3.12 and later (#71)
- Fix entry creation and sorting, broken since the removal of `future`
- Support Flask 2.2 to 3.1 (#67)
- Release to PyPI from GitHub Actions when a `v*` tag is pushed

# Version 0.6.6

- #29 Hide milisecond in Last modified column
- Update the doc : FAI is no more supported on python 3.5 because the Flask dependancy (use f-string)

# Version 0.6.5

- Update the dependency from werkzeug (thanks to @jardon)
