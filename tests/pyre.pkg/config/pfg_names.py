#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader accepts names whose levels hold spaces, letters of any alphabet, and punctuation
other than its own separators
"""


def test() -> None:
    """
    Decode keys and sections with unusual levels, and check the keys of the settings
    """
    # support
    import io
    import pyre

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # a source with unusual names
    text = "\n".join(
        [
            # a section with a space, and a key with several
            "my app:",
            "    a name with many words = off",
            # greek letters
            "mc-π:",
            "    μ = 0",
            # braces, a hash in a key, and dashes
            "{a}.b-c:",
            "    x#y = 1",
            "",
        ]
    )
    # decode it
    events = codec.decode(uri="pfg_names.pfg", source=io.StringIO(text), locator=None)
    # collect the settings by key
    settings = {".".join(event.key): event.value for event in events}
    # check them
    assert settings == {
        "my app.a name with many words": "off",
        "mc-π.μ": "0",
        "{a}.b-c.x#y": "1",
    }, settings

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
