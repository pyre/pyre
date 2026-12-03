# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import contacts


# the contact manager
class Plexus(contacts.plexus, family="contacts.shells.plexus"):
    """
    contacts keeps a contact list in a database: it makes and runs the database, loads contacts
    from csv files, and reports what is in effect
    """

    # types
    from .Action import Action as pyre_action

    # the journal channels the contact manager puts under the control of its users, as (severity,
    # name) pairs; each one is configured through '{nickname}.journal.{severity}.{name}', e.g. to
    # decide whether it stops the application
    journalChannels = (
        # the rows a load cannot read, or the database refuses
        ("error", "contacts.ingest"),
    )

    # support for the help system
    def pyre_banner(self):
        """
        Generate the help banner
        """
        # my summary
        yield from self.pyre_showSummary(indent="")
        # all done
        return

    # pyre framework hooks
    def pyre_journalChannels(self):
        """
        Generate the (severity, name) pairs of the journal channels users may configure: the ones
        i own, followed by the ones the user asked for that i don't
        """
        # the ones i own
        yield from self.journalChannels
        # go through the ones the user asked for
        for channel in super().pyre_journalChannels():
            # skip the ones i own, so none is configured twice
            if channel in self.journalChannels:
                # move on
                continue
            # and hand off the rest
            yield channel
        # all done
        return

    # interactive session management
    def pyre_interactiveSessionContext(self, context=None):
        """
        Go interactive
        """
        # prime the execution context
        context = context or {}
        # grant access to my package
        context["contacts"] = contacts
        # and chain up
        return super().pyre_interactiveSessionContext(context=context)


# end of file
