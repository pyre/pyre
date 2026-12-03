# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import contacts


# the requirements of a store
class Store(contacts.protocol, family="contacts.stores"):
    """
    The requirements of the places a contact list is kept: a database, and whatever runs it
    """

    # the default implementation
    @classmethod
    def pyre_default(cls, **kwds):
        """
        The suggested implementation of the {Store} protocol
        """
        # the database in a postgres cluster of its own
        from ..stores.Postgres import Postgres

        # hand it off
        return Postgres

    # obligations
    @contacts.provides
    def init(self, **kwds):
        """
        Make the database, and whatever runs it, unless they are there, and leave it ready to
        take connections
        """

    @contacts.provides
    def start(self, **kwds):
        """
        Start the server of the database
        """

    @contacts.provides
    def stop(self, **kwds):
        """
        Stop the server of the database
        """

    @contacts.provides
    def restart(self, **kwds):
        """
        Stop the server of the database, and start it again
        """

    @contacts.provides
    def remove(self, **kwds):
        """
        Delete the database, with everything in it, and whatever runs it; with {disposable}, a
        database whose settings do not allow it to go is deleted as well
        """

    @contacts.provides
    def status(self, **kwds):
        """
        Describe where the database lives, whether it has been made, and whether it takes
        connections
        """

    @contacts.provides
    def ready(self, **kwds):
        """
        Check whether the database takes connections
        """

    @contacts.provides
    def server(self, **kwds):
        """
        Make a server that talks to the database
        """


# end of file
