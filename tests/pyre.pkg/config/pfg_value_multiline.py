#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader collects the lines indented below a setting with no value on its line
"""


def test() -> None:
    """
    Decode values that span several lines, and check what they hold
    """
    # support
    import io
    import pyre

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # a section with values of several lines
    text = "\n".join(
        [
            "a:",
            # a list, one entry per line
            "    names =",
            "        uniform,",
            "        gaussian,",
            # lines indented unevenly, with a blank line and a comment among them
            "    text =",
            "          first",
            "",
            "        ; not part of the value",
            "        second ; nor this",
            # a line that looks like a section, inside a value
            "    odd =",
            "        b:",
            # a setting after the values
            "    x = 1",
            "",
        ]
    )
    # decode it
    events = codec.decode(uri="pfg_value_multiline.pfg", source=io.StringIO(text), locator=None)
    # collect the settings by key
    settings = {".".join(event.key): event.value for event in events}
    # check them
    assert settings == {
        "a.names": "uniform,\ngaussian,",
        "a.text": "first\nsecond",
        "a.odd": "b:",
        "a.x": "1",
    }, settings

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
