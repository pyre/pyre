#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader removes the comment after a value, and the blanks around it
"""


def test() -> None:
    """
    Decode values followed by comments, and check what they hold
    """
    # support
    import io
    import pyre

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # a section with values followed by comments
    text = "\n".join(
        [
            "a:",
            # a value and a comment
            "    x = 1 ; the first",
            # a comment and no value
            "    y = ; nothing",
            # a value with equal signs and colons, and a comment
            "    url = http://host:80/p?q=1 ; where",
            # a value with blanks around it
            "    z =    v   ",
            "",
        ]
    )
    # decode it
    events = codec.decode(uri="pfg_value_comment.pfg", source=io.StringIO(text), locator=None)
    # collect the settings by key
    settings = {".".join(event.key): event.value for event in events}
    # check them
    assert settings == {
        "a.x": "1",
        "a.y": "",
        "a.url": "http://host:80/p?q=1",
        "a.z": "v",
    }, settings

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
