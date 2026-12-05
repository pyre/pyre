# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Measure import Measure


# declaration
class Reference(Measure):
    """
    A column that holds the values of a field of another table, its referent, whose type it takes
    """

    # interface
    @property
    def referent(self):
        """
        The field whose values i hold: the one my key names, or the primary key of the table it
        names, found when i am asked, so the key may be declared after me
        """
        # the fields i refer to
        targets = self._foreign.targets()
        # one of them
        if len(targets) == 1:
            # is my referent
            return targets[0].field
        # the others leave me without a type; the table i refer to
        table = self._foreign.table
        # what is wrong
        complaint = (
            f"column {self.name!r} refers to table {table.pyre_name!r}, whose primary key is "
            f"made of {len(targets)} fields; a column holds the values of one field"
        )
        # get the journal
        import journal

        # make a channel
        channel = journal.firewall("pyre.db")
        # and complain
        channel.log(complaint)
        # get the exceptions
        from .. import exceptions

        # past the complaint, i have no type, so whatever needs one is refused
        raise exceptions.InterfaceError(diagnostic=complaint)

    def coerce(self, value, **kwds):
        """
        Convert {value} into the type of my referent, whose values i hold
        """
        # my referent knows how, and leaves the special values and the slots alone
        return self.referent.coerce(value=value, **kwds)

    # visiting
    def _pyre_identify(self, authority, **kwds):
        """
        Let {authority} know what i am: a column that holds the values of my referent
        """
        # my referent knows
        return self.referent._pyre_identify(authority=authority, **kwds)

    # meta-methods
    def __init__(self, key=None, onDelete=None, onUpdate=None, **kwds):
        # chain up with the settings i share with every column
        super().__init__(**kwds)
        # and set up my foreign key: what i refer to, and the actions on its changes
        self._foreign = self.foreign(key=key, onDelete=onDelete, onUpdate=onUpdate)
        # all done
        return


# end of file
