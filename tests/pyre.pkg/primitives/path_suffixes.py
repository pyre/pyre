#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check how the name of a path splits into its stem and suffixes, hidden files included: a leading
dot starts an extension, as it does everywhere else in the name
"""


def test():
    # the home of the factory
    import pyre.primitives

    # the factory
    path = pyre.primitives.path

    # the name, the stem, the final suffix, and all the suffixes of a few paths
    cases = (
        # a file with several suffixes
        ("/tmp/data.tar.gz", "data.tar.gz", "data.tar", ".gz", [".tar", ".gz"]),
        # a file without any
        ("a/README", "README", "README", "", []),
        # a hidden file, whose name is all extension
        ("~/.bashrc", ".bashrc", "", ".bashrc", [".bashrc"]),
        # a hidden file with another extension
        ("~/.pyre.yaml", ".pyre.yaml", ".pyre", ".yaml", [".pyre", ".yaml"]),
        # the root of the filesystem
        ("/", "/", "/", "", []),
    )

    # go through them
    for spec, name, stem, suffix, suffixes in cases:
        # make a path
        p = path(spec)
        # and check each part of its name: the whole of it
        assert p.name == name, f"{spec}: name {p.name!r}"
        # what precedes its final suffix
        assert p.stem == stem, f"{spec}: stem {p.stem!r}"
        # the final suffix
        assert p.suffix == suffix, f"{spec}: suffix {p.suffix!r}"
        # and all of them
        assert list(p.suffixes) == suffixes, f"{spec}: suffixes {list(p.suffixes)}"

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # do...
    test()


# end of file
