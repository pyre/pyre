#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the history of the tables of the contact list collects its steps from the modules of its
package, one for each version past the first
"""


def test():
    """
    Ask the history for its steps and its version
    """
    # access the package
    import contacts

    # the history of the tables
    history = contacts.migrations.history
    # reaches the second version
    assert history.version == 2, history.version
    # with one step
    assert list(history.steps) == [2], history.steps
    # that indexes the people by their name
    (operation,) = history.steps[2]
    # by making the index
    assert isinstance(operation, contacts.db.migrations.createIndex), operation
    # that goes by its name
    assert operation.name == "people_name_index", operation.name
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
