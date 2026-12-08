#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader reads an escaped semicolon in a value as a semicolon, and leaves other
backslashes alone
"""


def test() -> None:
    """
    Decode values with escaped semicolons and other backslashes, and check what they hold
    """
    # support
    import io
    import pyre

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # a section with values that hold backslashes
    text = "\n".join(
        [
            "a:",
            # an escaped semicolon, followed by a comment
            r"    path = /usr/bin\;/bin ; the search path",
            # a backslash that escapes nothing
            r"    pattern = \d+\.\d*",
            # an escaped semicolon on a continuation line
            "    lines =",
            r"        one\;two",
            "",
        ]
    )
    # decode it
    events = codec.decode(uri="pfg_escape_semicolon.pfg", source=io.StringIO(text), locator=None)
    # collect the settings by key
    settings = {".".join(event.key): event.value for event in events}
    # check them
    assert settings == {
        "a.path": "/usr/bin;/bin",
        "a.pattern": r"\d+\.\d*",
        "a.lines": "one;two",
    }, settings

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
