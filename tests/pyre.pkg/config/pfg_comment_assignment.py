#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader treats a commented setting as a comment, even when it holds an equal sign
"""


def test() -> None:
    """
    Decode sources with commented settings, and check only the live settings come back
    """
    # support
    import io
    import pyre

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # the texts, and the settings each one holds
    cases = [
        # a commented setting inside a section
        ("app:\n    ; shell = mpi.shells.mpirun\n    steps = 10\n", {"app.steps": "10"}),
        # a commented setting at the top level
        ("; shell = mpi.shells.mpirun\napp:\n    steps = 10\n", {"app.steps": "10"}),
        # a commented setting with no margin, inside a section
        (
            "app:\n    steps = 10\n;    shell = mpirun\n    nodes = 2\n",
            {"app.steps": "10", "app.nodes": "2"},
        ),
    ]
    # go through them
    for text, expected in cases:
        # decode the text
        events = codec.decode(
            uri="pfg_comment_assignment.pfg", source=io.StringIO(text), locator=None
        )
        # collect the settings by key
        settings = {".".join(event.key): event.value for event in events}
        # and check them
        assert settings == expected, (text, settings)

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
