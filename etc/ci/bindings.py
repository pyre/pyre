#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import argparse
import ctypes
import importlib
import importlib.metadata
import os
import sys
import sysconfig

# the description of the program, for the help screen
DESCRIPTION = """
Check the bindings of an installation of pyre: import every extension module it holds, confirm
that the packages publish their bindings, and that the loader picked one copy of each of our
libraries, from the installation itself and not from among its python packages. The installation
is a prefix made by cmake, wherever it has been moved, or, without one, the environment of the
interpreter running the check, as pip installs a wheel or a source distribution into it
"""

# the libraries of ours the extension modules load
LIBRARIES = ("libpyre", "libjournal")
# the packages that publish bindings, and the names they publish them under
BINDINGS = (("journal", "libjournal"), ("pyre", "libpyre"))
# the extension modules of this interpreter end with this suffix
SUFFIX = sysconfig.get_config_var("EXT_SUFFIX")


def extensions(packages: str) -> list[str]:
    """
    Collect the dotted names of the extension modules under {packages}
    """
    # the extension modules are the shared objects in the package tree
    names = []
    # visit every folder in the tree
    for folder, _, files in os.walk(packages):
        # and every shared object in it
        for filename in files:
            # skip anything that is not an extension module
            if not filename.endswith(SUFFIX):
                # by moving on to the next one
                continue
            # the module name is the filename without the suffix
            module = filename.removesuffix(SUFFIX)
            # and its package is the path of its folder relative to the root of the tree
            package = os.path.relpath(folder, packages).replace(os.sep, ".")
            # put them together
            names.append(f"{package}.{module}")
    # sort them, so the report is stable
    names.sort()
    # and hand them off
    return names


def distributed() -> list[str]:
    """
    Collect the dotted names of the extension modules the pyre distribution installed
    """
    # the files of the distribution, relative to the folder of the python packages
    files = importlib.metadata.distribution("pyre").files
    # an installation that did not record them has none to offer
    if files is None:
        # so there are no extension modules to find
        return []
    # the extension modules among them, as module names
    names = sorted(
        str(path).removesuffix(SUFFIX).replace("/", ".")
        for path in files
        if str(path).endswith(SUFFIX)
    )
    # hand them off
    return names


def loaded() -> list[str]:
    """
    Collect the paths of the shared libraries loaded in this process
    """
    # on macOS, the dynamic loader enumerates its images
    if sys.platform == "darwin":
        # get the loader
        dyld = ctypes.CDLL(None)
        # its image names are c strings
        dyld._dyld_get_image_name.restype = ctypes.c_char_p
        # collect them
        images = [
            dyld._dyld_get_image_name(index).decode() for index in range(dyld._dyld_image_count())
        ]
        # and hand them off
        return images
    # elsewhere, the memory map of the process names every file mapped into it
    with open("/proc/self/maps") as stream:
        # the path, when there is one, is the sixth field of each line
        images = {fields[5] for fields in map(str.split, stream) if len(fields) > 5}
    # hand them off
    return sorted(images)


def main() -> int:
    """
    Import the extension modules of an installation and check where their libraries came from
    """
    # build the parser
    parser = argparse.ArgumentParser(description=DESCRIPTION)
    # the prefix
    parser.add_argument(
        "prefix",
        nargs="?",
        help="a prefix made by cmake; the environment of this interpreter if absent",
    )
    # parse the command line
    arguments = parser.parse_args()
    # a prefix made by cmake
    if arguments.prefix is not None:
        # in the spelling the loader reports
        prefix = os.path.realpath(arguments.prefix)
        # keeps its python packages in a folder of its own
        packages = os.path.join(prefix, "packages")
        # which must be importable
        sys.path.insert(0, packages)
        # and holds the extension modules
        names = extensions(packages)
    # otherwise, the environment of this interpreter
    else:
        # in the spelling the loader reports
        prefix = os.path.realpath(sys.prefix)
        # keeps its python packages where its install scheme says
        packages = os.path.realpath(sysconfig.get_path("platlib"))
        # and the extension modules are the ones the distribution installed
        names = distributed()

    # collect the failures
    failures = []
    # an installation without extension modules is broken in a way this check cannot judge
    if not names:
        # so say so
        failures.append(f"no extension modules in '{packages}'")
    # import each one
    for name in names:
        # attempt to load it
        try:
            # by name
            importlib.import_module(name)
        # a module whose libraries cannot be found does not load
        except ImportError as error:
            # record it
            failures.append(f"{name}: {error}")

    # go through the packages that publish bindings
    for package, binding in BINDINGS:
        # import the package
        module = importlib.import_module(package)
        # it publishes {None} when its extension module does not load
        if getattr(module, binding) is None:
            # which is a failure
            failures.append(f"{package}.{binding}: not loaded")

    # sort the libraries the loader picked by the library of ours they are a copy of
    copies = {library: [] for library in LIBRARIES}
    # go through them
    for image in loaded():
        # in the spelling of the prefix
        image = os.path.realpath(image)
        # and look for ours among them
        for library in LIBRARIES:
            # which may carry a suffix, as the copies the wheel repair tools bundle do
            if os.path.basename(image).startswith(library):
                # file it
                copies[library].append(image)
    # check the copies of each library
    for library, images in copies.items():
        # there must be exactly one
        if len(images) != 1:
            # record the ones that do not have one
            failures.append(f"{library}: {len(images)} copies loaded: {images}")
        # each one
        for image in images:
            # must come from the installation
            if not image.startswith(prefix + os.sep):
                # record the ones that do not
                failures.append(f"{image}: loaded from outside '{prefix}'")
            # and not from among its python packages
            if image.startswith(packages + os.sep):
                # record the ones that do
                failures.append(f"{image}: loaded from among the python packages")

    # report the failures
    for failure in failures:
        # one per line
        print(failure)
    # and turn them into the exit status
    return 1 if failures else 0


# bootstrap
if __name__ == "__main__":
    # run the check
    status = main()
    # and report its outcome
    raise SystemExit(status)


# end of file
