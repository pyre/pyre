#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a sqlite server reproduces a table whose rows refer to rows that come after them
"""


def test():
    """
    Reproduce a table of two nodes, the first of which refers to the second, and compare the rows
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
    # with the table
    source.createTable(Node)
    # a node without a parent
    source.insert(Node.pyre_immutable(id=2, parent=None))
    # and one that refers to it, which sqlite reads back first, in the order of its keys
    source.insert(Node.pyre_immutable(id=1, parent=2))
    # the target, another database in memory
    target = pyre.db.sqlite(name="reproduce_target").attach()
    # reproduce the table
    target.reproduce(source=source, tables=(Node,))
    # the rows of the target
    reproduced = sorted((row.id, row.parent) for row in target.select(query=Node))
    # are those of the source
    assert reproduced == [(1, 2), (2, None)], reproduced
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
