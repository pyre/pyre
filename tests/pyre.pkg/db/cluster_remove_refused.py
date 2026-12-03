#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
A postgres cluster that is not disposable is not removed, and its data directory is left as it
is
"""


def test():
    """
    Ask a cluster that is not disposable to go, and check the refusal and its data directory
    """
    # externals
    import os

    # get the journal
    import journal

    # and the package
    import pyre.db

    # a cluster
    cluster = pyre.db.backends.postgres.cluster(name="cluster")
    # whose data live beside this driver, named after it
    cluster.data = "cluster_remove_refused"
    # which holds something
    os.makedirs(cluster.data, exist_ok=True)
    # that a removal would take with it
    marker = cluster.data / "kept"
    # so mark it
    marker.touch()

    # the refusal is expected, so its report goes nowhere
    journal.error("pyre.db.cluster").device = journal.trash()

    # attempt to
    try:
        # remove the cluster
        cluster.remove()
    # which is refused
    except journal.ApplicationError as error:
        # with a report that says so
        assert "was not removed" in "\n".join(error.page), error.page
    # anything else
    else:
        # is a failure
        assert False, "the removal was not refused"
    # and the data directory is as it was
    assert marker.exists()

    # all done
    return cluster


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
