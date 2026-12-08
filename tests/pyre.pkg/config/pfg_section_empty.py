#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader accepts a section that holds nothing, and ends it at the next line at its level
"""


def test() -> None:
    """
    Decode sources with empty sections, and check the settings land where they belong
    """
    # support
    import io
    import pyre

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # the texts, and the settings each one holds
    cases = [
        # an empty section at the end of the source
        ("a:\n", {}),
        # an empty section before a sibling
        ("a:\nb:\n    x = 1\n", {"b.x": "1"}),
        # an empty section followed by a setting at its own level
        ("a:\nx = 1\n", {"x": "1"}),
        # an empty nested section followed by a setting of its parent
        ("a:\n    b:\n    x = 1\n", {"a.x": "1"}),
        # an empty nested section at the end of its parent
        ("a:\n    x = 1\n    b:\ny = 2\n", {"a.x": "1", "y": "2"}),
    ]
    # go through them
    for text, expected in cases:
        # decode the text
        events = codec.decode(uri="pfg_section_empty.pfg", source=io.StringIO(text), locator=None)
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
