from flask import Blueprint


def make_blueprint():
    return Blueprint('test', __name__)
