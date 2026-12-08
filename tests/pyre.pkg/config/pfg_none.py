#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader reads a value of a single '!' as unset, and an escaped one as the text '!'
"""


def test() -> None:
    """
    Decode values spelled with '!', and check what they hold
    """
    # support
    import io
    import pyre

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # a section with values spelled with the marker
    text = "\n".join(
        [
            "a:",
            # the marker alone
            "    x = !",
            # the marker, followed by a comment
            "    y = ! ; use the default",
            # the marker, escaped
            r"    z = \!",
            # the marker inside some text
            "    w = hello!",
            # the marker as one line of a value of several
            "    v =",
            "        !",
            "        two",
            "",
        ]
    )
    # decode it
    events = codec.decode(uri="pfg_none.pfg", source=io.StringIO(text), locator=None)
    # collect the settings by key
    settings = {".".join(event.key): event.value for event in events}
    # check them
    assert settings == {
        "a.x": None,
        "a.y": None,
        "a.z": "!",
        "a.w": "hello!",
        "a.v": "!\ntwo",
    }, settings

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
