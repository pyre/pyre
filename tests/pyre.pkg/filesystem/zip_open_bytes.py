#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
A file in a zip filesystem may be opened with an explicit request for its bytes
"""


def test() -> None:
    """
    Build an archive with one file, and open it as bytes, the way a codec asks for its source
    """
    # support
    import zipfile
    import pyre.filesystem

    # the name of the archive, next to this driver, where it stays for inspection
    archive = "zip_open_bytes.zip"
    # build it
    with zipfile.ZipFile(file=archive, mode="w") as target:
        # with one file
        target.writestr("settings.pfg", "a:\n    x = 1\n")

    # open it as a filesystem
    home = pyre.filesystem.zip(root=archive).discover()
    # open the file, asking for bytes
    with home["settings.pfg"].open(mode="rb") as stream:
        # and read them
        contents = stream.read()
    # check them
    assert contents == b"a:\n    x = 1\n", contents

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # run the test
    test()


# end of file
