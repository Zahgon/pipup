import os
import subprocess
import warnings

warnings.filterwarnings("ignore")


class Freeze(object):
    """
    Handle getting information from 'pip freeze'
    """

    def __init__(self):
        self.lines = []

    def get(self):
        pass

    def find(self, pattern):
        """ Find a pattern or package in pip list """
        pass
