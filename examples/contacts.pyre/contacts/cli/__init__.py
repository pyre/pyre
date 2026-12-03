# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The commands of the contact manager
"""

# support
import contacts

# the requirements of the commands
from ..shells import action


# the commands
@contacts.foundry(implements=action, tip="make, start, stop and remove the database")
def cluster():
    """
    Make, start, stop and remove the database of the contact list
    """
    # get the command
    from .Cluster import Cluster

    # and hand it off
    return Cluster


@contacts.foundry(implements=action, tip="load contacts from csv files")
def load():
    """
    Load contacts from csv files, one for each table, named after it
    """
    # get the command
    from .Load import Load

    # and hand it off
    return Load


@contacts.foundry(implements=action, tip="report what the contact list holds in effect")
def report():
    """
    Report the people, companies and products in the contact list, with what is in effect
    """
    # get the command
    from .Report import Report

    # and hand it off
    return Report


@contacts.foundry(implements=action, tip="copy a contact list from another store")
def move():
    """
    Copy a contact list from another store into the store of this one
    """
    # get the command
    from .Move import Move

    # and hand it off
    return Move


# end of file
