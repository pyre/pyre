# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import journal
import contacts


# a contact list in a sqlite file
class SQLite(
    contacts.component, family="contacts.stores.sqlite", implements=contacts.protocols.store
):
    """
    A contact list kept in a sqlite database, a file that needs no server
    """

    # user configurable state
    # the database
    database = contacts.properties.path()
    database.default = "contacts.sql"
    database.doc = "the file that holds the database"

    # obligations
    @contacts.export
    def init(self, **kwds):
        """
        Make the database, unless it is there
        """
        # connecting to a database that is not there makes it
        self.server().attach().detach()
        # all done
        return self

    @contacts.export
    def start(self, **kwds):
        """
        A sqlite database has no server to start
        """
        # say so
        return self.serverless(action="start")

    @contacts.export
    def stop(self, **kwds):
        """
        A sqlite database has no server to stop
        """
        # say so
        return self.serverless(action="stop")

    @contacts.export
    def restart(self, **kwds):
        """
        A sqlite database has no server to restart
        """
        # say so
        return self.serverless(action="restart")

    @contacts.export
    def remove(self, **kwds):
        """
        Delete the database, with everything in it
        """
        # if the file is there
        if self.database.exists():
            # delete it
            self.database.unlink()
        # all done
        return self

    @contacts.export
    def status(self, **kwds):
        """
        Describe where the database lives, and whether it has been made
        """
        # assemble the description
        return {
            "store": "sqlite",
            "database": self.database,
            "made": self.database.exists(),
        }

    @contacts.export
    def ready(self, **kwds):
        """
        Check whether the database is there, which is all it takes to connect to it
        """
        # a database that has been made takes connections
        return self.database.exists()

    @contacts.export
    def server(self, **kwds):
        """
        Make a server that talks to my database
        """
        # make one, named after me
        return contacts.db.sqlite(name=f"{self.pyre_name}.connection", database=str(self.database))

    # implementation details
    def serverless(self, action):
        """
        Report that there is no server to carry out {action} on
        """
        # make a channel
        channel = journal.warning("contacts.stores.sqlite")
        # and say why there is nothing to do
        channel.log(f"the database in '{self.database}' has no server to {action}")
        # all done
        return self


# end of file
