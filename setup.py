#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import os
import sysconfig

# the build tools
import pybind11
import setuptools
import skbuild

# and the version tool
from setuptools_scm import get_version


def version() -> str:
    """
    Resolve the package version from the git tag, falling back to the sdist
    metadata when the build happens outside a git checkout.
    """
    # attempt to
    try:
        # ask git: a checkout knows its tag, and a tarball made by git archive carries it in
        # .git_archival.txt
        return get_version(root=".", relative_to=__file__, local_scheme="no-local-version")
    # if neither is available
    except LookupError:
        # we are building from an sdist, where setuptools_scm has already recorded the version
        # in the PKG-INFO it generated
        info = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PKG-INFO")
        # open it
        with open(info) as stream:
            # go through its lines
            for line in stream:
                # until the one that records the version
                if line.startswith("Version:"):
                    # and hand it off
                    return line.split(":", 1)[1].strip()
        # a PKG-INFO without a version leaves nothing to fall back on
        raise


# the full PEP 440 version for the python package metadata
pyreVersion = version()
# cmake's project(VERSION ...) wants a bare X.Y.Z, not 1.12.7.dev161+g0123abc
cmakeVersion = pyreVersion.split("+")[0].split(".dev")[0]

# where cmake installs the python packages, relative to its prefix: the same {packages}
# folder the sources live in and mm installs to. scikit-build matches what cmake installs
# against the source folder of each declared package, and merges a match into the package at
# the root of the wheel, which pip installs into {site-packages}; anything else, the libraries
# among them, goes to the wheel's data tree, which pip installs at the root of the environment.
# the extension modules belong in the packages, so they are installed in this folder and
# nowhere else
packageDir = "packages"

# where pip puts the packages, relative to the root of the data tree; cmake points the
# extension modules at the libraries from there, rather than from the folder it installs them in
finalPackageDir = os.path.relpath(sysconfig.get_path("platlib"), sysconfig.get_path("data"))

# the python packages, as the {[tool.setuptools.packages.find]} table in {pyproject.toml}
# declares them; scikit-build classifies what cmake installs by this list, not by the table:
# a cmake-installed file that falls inside one of these packages joins it at the root of the
# wheel, and anything else goes to the wheel's data tree
packages = setuptools.find_packages(
    where="packages", include=["pyre*", "journal*", "merlin*", "mpi*", "gsl*", "survey*", "cuda*"]
)

# invoke
skbuild.setup(
    # the version derived from the git tag
    version=pyreVersion,
    # the python packages, and where their sources are
    packages=packages,
    package_dir={"": "packages"},
    # for cmake
    cmake_args=[
        # pybind11
        f"-Dpybind11_DIR={pybind11.get_cmake_dir()}",
        # pyre version, in case the build happens outside the git repo
        f"-DPYRE_VERSION={cmakeVersion}",
        # install the packages where scikit-build looks for them
        f"-DPYRE_DEST_PACKAGES={packageDir}",
        # and tell cmake where they end up
        f"-DPYRE_FINAL_PACKAGES={finalPackageDir}",
        # a wheel carries no tests, so building them only costs time, and a test may need a newer
        # platform than the wheel targets, e.g. {std::filesystem} on macOS before 10.15
        "-DPYRE_BUILD_TESTING=OFF",
        # install the libraries in {lib} on every platform, where environments look for them,
        # rather than in {lib64}, which some linux distributions, e.g. the manylinux images, prefer
        "-DCMAKE_INSTALL_LIBDIR=lib",
    ],
)


# end of file
