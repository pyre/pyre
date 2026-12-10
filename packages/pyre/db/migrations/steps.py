# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import importlib
import pkgutil
import re

# the names of the modules of steps: {v} followed by the version the step reaches
pattern = re.compile(r"v(?P<version>[0-9]+)")


def steps(package):
    """
    Collect the steps in {package}, a package with a module for each version past the first,
    named {v} and the version, whose {operations} reach it from the one before
    """
    # the steps, by the version they reach
    found = {}
    # go through the modules of the package
    for module in pkgutil.iter_modules(package.__path__):
        # a module named after a version
        match = pattern.fullmatch(module.name)
        # holds a step
        if match is None:
            # the others are none of my business
            continue
        # load it
        step = importlib.import_module(f"{package.__name__}.{module.name}")
        # and record its operations under the version they reach
        found[int(match.group("version"))] = tuple(step.operations)
    # hand them over
    return found


# end of file
