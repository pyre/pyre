# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import contacts

# the cluster the database lives in, unless told otherwise
from .Cluster import Cluster


# a contact list in a postgres cluster
class Postgres(
    contacts.component, family="contacts.stores.postgres", implements=contacts.protocols.store
):
    """
    A contact list kept in a database of its own, in a postgres cluster the store makes and runs
    """

    # user configurable state
    # the cluster
    cluster = contacts.db.cluster()
    cluster.default = Cluster
    cluster.doc = "the postgres cluster that holds the database"

    # the database
    database = contacts.properties.str()
    database.default = "contacts"
    database.doc = "the name of the database"

    # obligations
    @contacts.export
    def init(self, **kwds):
        """
        Make the cluster and the database, unless they are there, and leave the server running
        """
        # make the cluster, unless it is there
        self.cluster.init()
        # if it could not be made
        if not self.cluster.initialized():
            # the cluster has said why
            return self
        # start its server, unless it is running
        self.cluster.start()
        # if it could not be started
        if not self.cluster.status():
            # the cluster has said why
            return self
        # connect to the database every cluster has
        maintenance = self.connection(database="postgres").attach()
        # make mine, unless it is there
        maintenance.createDatabase(name=self.database, existOk=True)
        # and let go
        maintenance.detach()
        # all done
        return self

    @contacts.export
    def start(self, **kwds):
        """
        Start the server of a cluster that has been made
        """
        # start it, unless it is running; the cluster complains when it has not been made
        self.cluster.start()
        # all done
        return self

    @contacts.export
    def stop(self, **kwds):
        """
        Stop the server of the cluster
        """
        # stop it, unless it is not running
        self.cluster.stop()
        # all done
        return self

    @contacts.export
    def restart(self, **kwds):
        """
        Stop the server of the cluster, and start it again
        """
        # stop it, then start it
        return self.stop().start()

    @contacts.export
    def remove(self, disposable=False, **kwds):
        """
        Stop the server of the cluster, and delete the cluster, with everything in it, when it is
        disposable, or when {disposable} says it may go
        """
        # a caller that allows the cluster to go
        if disposable:
            # makes it disposable
            self.cluster.disposable = True
        # the cluster stops its server, leaves alone a cluster that is not disposable, and a
        # directory that does not hold a cluster
        self.cluster.remove()
        # all done
        return self

    @contacts.export
    def status(self, **kwds):
        """
        Describe where the cluster lives, whether it has been made, and whether its server runs
        """
        # assemble the description
        return {
            "store": "postgres",
            "database": self.database,
            "data": self.cluster.data,
            "socket": self.cluster.sockets(),
            "made": self.cluster.initialized(),
            "running": self.cluster.status(),
        }

    @contacts.export
    def ready(self, **kwds):
        """
        Check whether the server of the cluster runs, so the database takes connections
        """
        # a server needs a cluster to run on, and the cluster knows whether its server runs
        return self.cluster.status()

    @contacts.export
    def server(self, **kwds):
        """
        Make a server that talks to my database
        """
        # through the socket of the server of my cluster
        return self.connection(database=self.database)

    # implementation details
    def connection(self, database):
        """
        Make a server that talks to {database} in my cluster, through the socket of its server
        """
        # make one, named after me and the database
        return contacts.db.postgres(
            name=f"{self.pyre_name}.{database}",
            database=database,
            hostname=str(self.cluster.sockets()),
            port=str(self.cluster.port),
            username=self.cluster.user,
        )


# end of file
