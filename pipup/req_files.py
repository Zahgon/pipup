import os
import re

import click

from .exceptions import ReqFileNotFound, ReqFileNotReadable, ReqFileNotWritable

UNPINNED_RE = re.compile(r"^[0-9a-zA-Z_\-]+$")


class ReqFile(object):
    """
    Class to manage a requirements file
    """

    file_path = None

    def __init__(self, path=None, file_name="requirements.txt", auto_read=True):
        self.file_name = file_name
        self.exists = False

        if path is None:
            self.file_path = self.find_requirements_file()
        else:
            self.file_path = path

        if self.file_path is not None:
            self.exists = True

        # Store requirements lines
        self.lines = []
        self.packages = {}

        if auto_read:
            self.read(self.file_path)

    def find_requirements_file(self):
        """
        Find the first requirements file matching file_name
        """
        pass

    def read(self, path):
        """
        Read in requirements file
        """
        pass

    def parse_line(self, line, line_number):
        """
        Parse a line of our requirements file for later use
        """
        pass

    def save(self, lines):
        """
        Save these lines to the requirements.txt file
        """
        pass
