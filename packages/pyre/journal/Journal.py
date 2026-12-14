# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import pyre


# the specification for the top level channel manager
class Journal(pyre.protocol, family="pyre.journal"):
    """
    Specification of the manager of the application journal channels
    """

    # user configurable state
    # how much of its metadata a message shows; the journal keeps its own level while this is unset
    decor = pyre.properties.int()
    decor.default = None
    decor.doc = "the level of decoration that is included in the output"

    # the highest level of detail that makes it to the output; the journal keeps its own while
    # this is unset
    detail = pyre.properties.int()
    detail.default = None
    detail.doc = "the maximum level of detail that is included in the output"

    # what each level of indentation adds to the front of a line; the journal keeps its own while
    # this is unset
    margin = pyre.properties.str()
    margin.default = None
    margin.doc = "the decoration to add to indented output"

    # the note whose value tags the messages meant for users; the journal keeps its own choice
    # while this is unset
    tag = pyre.properties.str()
    tag.default = None
    tag.doc = "the name of the note that tags the messages"

    # the channels whose state the user controls
    channels = pyre.properties.list(schema=pyre.properties.tuple(schema=pyre.properties.str()))
    channels.doc = "the list of channels to place under the control of the user"

    # interface obligations
    @pyre.provides
    def register(self, app, name):
        """
        Register the application name with the journal
        """

    # framework hooks
    @classmethod
    def pyre_default(cls, **kwds):
        """
        Provide a default implementation
        """
        # i have one of those
        from .Chronicler import Chronicler

        # so hand it off
        return Chronicler


# end of file
