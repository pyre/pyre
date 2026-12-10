# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import contacts


# the requirements of a contact list
class Book(contacts.protocol, family="contacts.books"):
    """
    The requirements of a contact list kept in a database
    """

    # the default implementation
    @classmethod
    def pyre_default(cls, **kwds):
        """
        The suggested implementation of the {Book} protocol
        """
        # the one contact list there is
        from ..Book import Book

        # hand it off
        return Book

    # obligations
    @contacts.provides
    def init(self, **kwds):
        """
        Make whatever the contact list is missing, from its database to its tables, and leave it
        ready to take connections
        """

    @contacts.provides
    def start(self, **kwds):
        """
        Start the server of the database of the contact list
        """

    @contacts.provides
    def stop(self, **kwds):
        """
        Stop the server of the database of the contact list
        """

    @contacts.provides
    def restart(self, **kwds):
        """
        Stop the server of the database of the contact list, and start it again
        """

    @contacts.provides
    def remove(self, **kwds):
        """
        Delete the database of the contact list, with everything in it; with {disposable}, a
        database whose settings do not allow it to go is deleted as well
        """

    @contacts.provides
    def status(self, **kwds):
        """
        Describe where the database of the contact list lives, and whether it takes connections
        """

    @contacts.provides
    def version(self, **kwds):
        """
        The version of the tables the database records, and the one their declarations reach
        """

    @contacts.provides
    def draft(self, **kwds):
        """
        Write the module of the step that would take the tables to their declarations
        """

    @contacts.provides
    def migrate(self, **kwds):
        """
        Take the tables to the version of their declarations, a step at a time
        """

    @contacts.provides
    def ingest(self, paths, **kwds):
        """
        Load the rows of the csv files among {paths}, and in the folders among them, into the
        tables the files are named after
        """

    @contacts.provides
    def report(self, **kwds):
        """
        Gather what the contact list holds in effect: people and the ways to reach them,
        companies and the people in them, products and what they cost
        """

    @contacts.provides
    def move(self, source, **kwds):
        """
        Copy the contact list kept in {source}, another store, into mine
        """


# end of file
