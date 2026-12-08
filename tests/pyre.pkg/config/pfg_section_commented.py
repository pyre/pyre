#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader accepts a section whose every setting is commented out
"""


def test() -> None:
    """
    Decode a source with a section whose settings are all switched off, and check the rest
    """
    # support
    import io
    import pyre

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # a section whose settings are commented out, followed by one that is live
    text = "\n".join(
        [
            "mpi:",
            "    ; shell = mpi.shells.mpirun",
            "    ; hosts = 4",
            "app:",
            "    steps = 10",
            "",
        ]
    )
    # decode it
    events = codec.decode(uri="pfg_section_commented.pfg", source=io.StringIO(text), locator=None)
    # collect the settings by key
    settings = {".".join(event.key): event.value for event in events}
    # only the live one is there
    assert settings == {"app.steps": "10"}, settings

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
