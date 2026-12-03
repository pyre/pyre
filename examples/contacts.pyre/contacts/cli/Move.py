# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import contacts


# the copy of a contact list from another store
class Move(contacts.shells.command, family="contacts.cli.move"):
    """
    Copy the contact list kept in another store into the store of this one, which must not have
    the tables yet
    """

    # user configurable state
    # the contact list
    book = contacts.protocols.book()
    book.doc = "the contact list"

    # and the store it copies from
    source = contacts.protocols.store()
    source.default = contacts.stores.sqlite
    source.doc = "the store that holds the contact list to copy"

    # interface
    @contacts.export
    def main(self, plexus, **kwds) -> int:
        """
        Copy the contact list
        """
        # ask the contact list to do it
        self.book.move(source=self.source)
        # all done
        return 0


# end of file
