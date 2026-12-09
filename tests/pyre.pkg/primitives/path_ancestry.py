#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check the names, the parents and the crumbs of absolute and relative paths
"""


def test():
    # the home of the factory
    import pyre.primitives

    # the factory
    path = pyre.primitives.path

    # the names, the parents and the crumbs of a few paths
    cases = (
        # an absolute path, whose ancestry ends at the root
        ("/a/b", ["a", "b"], ["/a", "/"], ["/a/b", "/a", "/"]),
        # a relative path, whose ancestry ends at the current directory
        ("a/b", ["a", "b"], ["a", "."], ["a/b", "a", "."]),
        # a relative path with a single level
        ("a", ["a"], ["."], ["a", "."]),
        # the root
        ("/", [], [], ["/"]),
        # and the current directory
        (".", [], [], ["."]),
    )

    # go through them
    for spec, names, parents, crumbs in cases:
        # make a path
        p = path(spec)
        # and check its ancestry: the names of its parts
        assert list(p.names) == names, f"{spec}: names {list(p.names)}"
        # its parents, nearest first
        assert list(map(str, p.parents)) == parents, f"{spec}: parents {list(p.parents)}"
        # and the trail from the top down to it
        assert list(map(str, p.crumbs)) == crumbs, f"{spec}: crumbs {list(p.crumbs)}"
        # the first parent
        for parent in p.parents:
            # is the immediate one
            assert parent == p.parent, f"{spec}: parent {p.parent}"
            # and that's enough
            break

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # do...
    test()


# end of file
