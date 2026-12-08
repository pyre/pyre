#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
A configuration file that is not utf-8 text is reported as an error, rather than stopping the
application
"""


def test() -> None:
    """
    Write a pfg file in latin-1, load it, and check the error that is recorded
    """
    # support
    import journal
    import pyre
    from pyre.config.exceptions import CharacterSetError

    # the file i load is malformed on purpose, and the executive says so; the checks below read
    # its pile of errors, so its warnings are not needed on the screen
    journal.warning("pyre.configuration").device = journal.trash()

    # the name of the file, next to this driver, where it stays for inspection
    uri = "configurator_charset.pfg"
    # write it in a character set other than utf-8
    with open(uri, mode="w", encoding="latin-1") as stream:
        # with a section
        print("pyre.tests.config.charset:", file=stream)
        # and a setting whose value is spelled differently in latin-1 and utf-8
        print("    name = café", file=stream)

    # get the executive
    executive = pyre.executive
    # count the errors it has seen so far
    before = len(executive.errors)
    # load the file, which must go through without raising
    pyre.loadConfiguration(uri)
    # get the errors it caused
    errors = executive.errors[before:]
    # there is exactly one
    assert len(errors) == 1, [str(error) for error in errors]
    # and it says the file is not text in the character set of its format
    assert isinstance(errors[0], CharacterSetError), str(errors[0])

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
