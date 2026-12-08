#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
A pfg file that starts with a byte order mark is read as if it didn't
"""


def test() -> None:
    """
    Write a pfg file that starts with a byte order mark, load it, and check its setting
    """
    # support
    import pyre

    # the name of the file, next to this driver, where it stays for inspection
    uri = "pfg_bom.pfg"
    # write it, starting with the mark that some editors place at the top of utf-8 files
    with open(uri, mode="w", encoding="utf-8-sig") as stream:
        # with a section
        print("pyre.tests.config.pfg.bom:", file=stream)
        # and a setting
        print("    name = probe", file=stream)

    # get the executive
    executive = pyre.executive
    # count the errors it has seen so far
    before = len(executive.errors)
    # load the file
    pyre.loadConfiguration(uri)
    # it raised no complaints
    assert len(executive.errors) == before, [str(error) for error in executive.errors[before:]]
    # and its setting is in the store under the name the file spells
    assert executive.nameserver["pyre.tests.config.pfg.bom.name"] == "probe"

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
