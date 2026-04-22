import click
import copy
import subprocess
import sys
import os
import warnings

from .req_files import ReqFile
from .freeze import Freeze

warnings.filterwarnings("ignore")

freeze = Freeze()


def handle_find(req, packages, clipboard=False):
    """ Find one or more packages """
    pass


def handle_install(req, packages, upgrade=False):
    """ Install or upgrade a package """
    pass


@click.command()
@click.option(
    "--upgrade",
    "-U",
    default=False,
    help="Upgrade if package already exists",
    is_flag=True,
)
@click.option(
    "--skip", "-s", default=False, help="Skip saving to requirements.txt", is_flag=True
)
@click.option(
    "--requirements",
    "-r",
    default=None,
    help="Path to requirements.txt file to update",
    type=click.Path(exists=True),
)
@click.argument("packages", nargs=-1)
def cli(upgrade, skip, requirements, packages):
    """
    Smart management of requirements.txt files
    """
    pass
