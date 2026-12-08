#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader refuses a section name that names more than one family
"""


def test() -> None:
    """
    Decode a section name with more than one '#', and check it is refused on its line
    """
    # support
    import io
    import pyre
    from pyre.config.exceptions import DecodingError

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # a section with two markers
    text = "a # b # c:\n    x = 1\n"
    # carefully
    try:
        # decode the text
        codec.decode(uri="pfg_section_names.pfg", source=io.StringIO(text), locator=None)
    # it must be refused
    except DecodingError as error:
        # with exactly one error
        assert len(error.errors) == 1, [str(fault) for fault in error.errors]
        # on the line of the section
        assert error.errors[0].locator.line == 1, str(error.errors[0])
    # if it is accepted
    else:
        # complain
        assert False, f"decoding {text!r} succeeded"

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
