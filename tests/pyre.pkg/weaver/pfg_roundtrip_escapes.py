#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that values the pfg reader treats specially survive a trip through a file written by the
pfg mill: semicolons, the marker of an unset value, unset values, and text of several lines
"""


def test() -> None:
    """
    Write the configuration of a component with the pfg mill, and read it back into another
    """
    # support
    import pyre

    # a component with text traits
    class Probe(pyre.component, family="pyre.tests.weaver.pfg.escapes.probe"):
        """
        A component with text values the reader treats specially
        """

        # text with semicolons, including one that is already escaped
        path = pyre.properties.str(default="x")
        # text that is the marker of an unset value
        bang = pyre.properties.str(default="x")
        # a value that is unset
        unset = pyre.properties.str(default="x")
        # text of several lines
        lines = pyre.properties.str(default="x")

    # make one
    original = Probe(name="original")
    # and give it its values
    original.path = r"/usr/bin;/bin;C:\tmp\;x"
    original.bang = "!"
    original.unset = None
    original.lines = "first\nsecond; with a semicolon\nthird"

    # make a weaver of configuration files
    weaver = pyre.weaver.weaver()
    # that writes pfg
    weaver.language = "pfg"
    # render the component
    document = original.pyre_renderTraitValues(renderer=weaver.language)
    # name the file after this test
    uri = "pfg_roundtrip_escapes.pfg"
    # a second component, configured by what the first one wrote, under a name of its own
    section = f"{original.pyre_spec}:"
    # open the file
    with open(uri, mode="w") as stream:
        # and write it
        for line in weaver.weave(document=document):
            # one line at a time, with the section of the original given to the copy
            print(line.replace(section, "pyre.tests.weaver.pfg.escapes.probe#copy:"), file=stream)

    # get the executive
    executive = pyre.executive
    # count the errors it has seen so far
    before = len(executive.errors)
    # restoring is plain configuration
    pyre.loadConfiguration(uri)
    # which raised no complaints
    assert len(executive.errors) == before, [str(error) for error in executive.errors[before:]]
    # build the copy
    copy = Probe(name="copy")

    # semicolons come back, and so do the backslashes that were text
    assert copy.path == original.path, repr(copy.path)
    # the marker comes back as text
    assert copy.bang == "!", repr(copy.bang)
    # an unset value comes back unset
    assert copy.unset is None, repr(copy.unset)
    # and text of several lines comes back with its lines
    assert copy.lines == original.lines, repr(copy.lines)

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
