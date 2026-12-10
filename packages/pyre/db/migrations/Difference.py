# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


class Difference:
    """
    A way a table in a database differs from its declaration: a table, column, constraint or
    index that is missing from the database, one the declarations do not have, or one that both
    have but describe differently
    """

    # meta-methods
    def __init__(self, table, subject, name, change, declared=None, held=None, **kwds):
        # chain up
        super().__init__(**kwds)
        # the name of the table
        self.table = table
        # what differs: "table", "column", "constraint" or "index"
        self.subject = subject
        # its name; the kind and the columns of a constraint the server keeps no name for
        self.name = name
        # how: "missing" from the database, "extra" in it, or "changed"
        self.change = change
        # the description of the declaration; {None} when there is none
        self.declared = declared
        # and the one of what the database holds; {None} when it holds none
        self.held = held
        # all done
        return

    def __repr__(self):
        # render what differs, and how
        return f"difference({self.table!r}, {self.subject!r}, {self.name!r}, {self.change!r})"


# end of file
