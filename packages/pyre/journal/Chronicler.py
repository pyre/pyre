# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import pyre
import journal

# my protocol
from .Journal import Journal

# the support channel managers
from .Debug import Debug
from .Firewall import Firewall
from .Error import Error
from .Warning import Warning
from .Informational import Informational


# the journal channel manager
class Chronicler(pyre.component, family="pyre.journal.chronicler", implements=Journal):
    """
    The top level manager of the application journal channels
    """

    # configurable state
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
    channels.doc = "a list of channels to place under the control of the user"

    # interface obligations
    @pyre.export
    def register(self, app, name):
        """
        Register the application name with the chronicler
        """
        # register the app name with the journal
        journal.application(name=name)
        # go through the {app} journal channels
        for severity, section in app.pyre_journalChannels():
            # get the channel factory
            factory = self.map[severity]
            # build the component name
            channelName = ".".join([name, "journal", severity, section])
            # make the channel
            channel = factory(name=channelName, section=section)
            # transfer its state
            channel.apply()
        # all done
        return

    # metamethods
    def __init__(self, **kwds):
        # chain up
        super().__init__(**kwds)
        # the channel index is a list of components that manage channel state
        self.index = []
        # the table that maps severity name to component factories
        self.map = {
            # for end users
            "error": Error,
            "warning": Warning,
            "info": Informational,
            # for developers
            "debug": Debug,
            "firewall": Firewall,
        }
        # all done
        return

    # framework hooks
    def pyre_configured(self, **kwds):
        """
        Hook invoked when the component configuration is complete
        """
        # chain up
        yield from super().pyre_configured(**kwds)

        # if the user picked a decoration level
        if self.decor is not None:
            # tell the chronicler
            journal.decor(level=self.decor)
        # if the user picked a maximum level of detail
        if self.detail is not None:
            # tell the chronicler
            journal.detail(level=self.detail)
        # if the user picked the decoration of indented lines
        if self.margin is not None:
            # tell the chronicler
            journal.margin(margin=self.margin)
        # if the user picked the note that tags the messages
        if self.tag is not None:
            # tell the chronicler
            journal.tag(name=self.tag)

        # all done
        return


# end of file
