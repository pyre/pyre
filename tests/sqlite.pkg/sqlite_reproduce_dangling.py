#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a sqlite server refuses to reproduce a table with a row that refers to a row that is
not there, and makes none of it
"""


def test():
    """
    Reproduce a table whose only node refers to a node that does not exist, and check the
    reproduction is refused and leaves nothing behind
    """
    # access the package
    import pyre.db

    # a table of nodes
    class Node(pyre.db.table, id="nodes"):
        """
        Nodes that refer to their parents
        """

        # the key
        id = pyre.db.int().primary()
        # and the parent
        parent = pyre.db.int()

    # which is another node
    Node.pyre_foreignKey(field=Node.parent, foreign=Node.id)

    # the source, a database in memory
    source = pyre.db.sqlite(name="reproduce_source").attach()
    # that does not hold its rows to their references
    source.execute("PRAGMA foreign_keys = OFF")
    # with the table
    source.createTable(Node)
    # and a node whose parent is not there
    source.insert(Node.pyre_immutable(id=1, parent=7))
    # the target, another database in memory
    target = pyre.db.sqlite(name="reproduce_target").attach()
    # attempt to
    try:
        # reproduce the table
        target.reproduce(source=source, tables=(Node,))
    # which is refused
    except pyre.db.exceptions.IntegrityError as error:
        # because of the reference
        assert "FOREIGN KEY" in error.diagnostic, error.diagnostic
    # anything else
    else:
        # is a failure
        assert False, "the dangling node was reproduced"
    # the table did not survive the refusal
    assert list(target.execute("SELECT name FROM sqlite_master WHERE name = 'nodes'")) == []
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
