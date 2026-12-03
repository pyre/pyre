# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import contacts


# the cluster of the contact list
class Cluster(contacts.db.backends.postgres.cluster, family="contacts.stores.cluster"):
    """
    The postgres cluster that holds the contact list, where it lives with the rest of the data of
    the user unless told otherwise; its server listens on its socket only
    """

    # user configurable state
    # where the data live
    data = contacts.properties.path()
    data.default = "~/.local/share/contacts/cluster"
    data.doc = "the data directory of the cluster"

    # where the server listens
    socket = contacts.properties.path()
    socket.default = "~/.local/share/contacts"
    socket.doc = "the directory of the socket of the server"

    # the superuser
    user = contacts.properties.str()
    user.default = "contacts"
    user.doc = "the superuser of the cluster"


# end of file
