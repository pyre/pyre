# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import journal
import contacts


# the management of the database
class Cluster(contacts.shells.panel, family="contacts.cli.cluster"):
    """
    Make, start, stop and remove the database of the contact list
    """

    # user configurable state
    # the contact list
    book = contacts.protocols.book()
    book.doc = "the contact list"

    # whether its database may be deleted
    disposable = contacts.properties.bool()
    disposable.default = False
    disposable.doc = "whether 'remove' may delete the database, with everything in it"

    # interface
    @contacts.export(tip="make whatever the contact list is missing, and start its server")
    def init(self, **kwds) -> int:
        """
        Make the database and the tables of the contact list that are missing, start its
        server, and show where it stands
        """
        # make what is missing
        self.book.init()
        # and show where it stands
        return self.show()

    @contacts.export(tip="start the server of the database")
    def start(self, **kwds) -> int:
        """
        Start the server of the database, and show where it stands
        """
        # start it
        self.book.start()
        # and show where it stands
        return self.show()

    @contacts.export(tip="show where the database stands")
    def status(self, **kwds) -> int:
        """
        Show where the database lives, whether it has been made, and whether it takes
        connections
        """
        # show it
        return self.show()

    @contacts.export(tip="stop the server of the database")
    def stop(self, **kwds) -> int:
        """
        Stop the server of the database, and show where it stands
        """
        # stop it
        self.book.stop()
        # and show where it stands
        return self.show()

    @contacts.export(tip="stop the server of the database, and start it again")
    def restart(self, **kwds) -> int:
        """
        Stop the server of the database, start it again, and show where it stands
        """
        # stop it and start it
        self.book.restart()
        # and show where it stands
        return self.show()

    @contacts.export(tip="delete the database, and everything in it, when it is disposable")
    def remove(self, **kwds) -> int:
        """
        Delete the database with everything in it, when it is disposable, and show where it
        stands
        """
        # remove it, when it may go
        self.book.remove(disposable=self.disposable)
        # and show where it stands
        return self.show()

    # implementation details
    def show(self) -> int:
        """
        Report where the database stands
        """
        # ask the contact list
        status = self.book.status()
        # make a channel
        channel = journal.info("contacts.cluster")
        # say which database
        channel.line(f"contacts in a {status['store']} database:")
        # indented
        channel.indent()
        # go through the rest of the description
        for label, value in status.items():
            # skipping the kind of store, which was named already
            if label == "store":
                # by moving on
                continue
            # a truth reads as an answer
            if isinstance(value, bool):
                # so spell it out
                value = "yes" if value else "no"
            # show each one
            channel.line(f"{label}: {value}")
        # back to the margin
        channel.outdent()
        # flush
        channel.log()
        # all done
        return 0


# end of file
