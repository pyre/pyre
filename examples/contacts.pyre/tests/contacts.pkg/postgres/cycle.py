#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Take a contact list through its life in a postgres cluster of its own: make it, load the
sample twice, report it, copy a contact list into it from a sqlite file, and remove it
"""


def test():
    """
    Run the life of a contact list in a cluster that lives beside this driver
    """
    # support
    import datetime
    import tempfile

    # access the package
    import contacts

    # the folder with the sample data
    data = contacts.primitives.path(__file__).resolve().parent.parent.parent.parent / "data"
    # and the day of the ingestion
    day = datetime.date(2026, 11, 28)
    # the folder this driver runs in
    here = contacts.primitives.path.cwd()

    # a cluster; the suite says where the server programs are
    cluster = contacts.stores.cluster(name="cluster")
    # its data live beside this driver, named after it
    cluster.data = here / "cycle"
    # its server listens on a socket in a short folder of its own, and nowhere else, since a path
    # to a socket holds about a hundred characters
    cluster.socket = tempfile.mkdtemp(prefix="contacts-")
    # it need not survive a crash
    cluster.durable = False
    # and it may be removed
    cluster.disposable = True
    # a contact list in a database of the cluster
    store = contacts.stores.postgres(name="cycle.store", cluster=cluster, database="cycle")
    # and its book
    book = contacts.book(name="cycle", store=store)

    # a contact list in a sqlite file named after this driver, kept for inspection
    source = contacts.stores.sqlite(name="cycle.source", database="cycle.sql")
    # and its book
    origin = contacts.book(name="cycle.origin", store=source)
    # which starts from scratch
    origin.remove()
    # holds the sample
    origin.init().ingest(paths=[data], day=day)
    # and reports it
    expected = origin.report(day=day)

    # remove whatever cluster an earlier run left
    cluster.remove()
    # and take the contact list through its life
    try:
        # make it
        book.init()
        # its server runs
        assert store.ready(), store.status()
        # load the sample
        book.ingest(paths=[data], day=day)
        # and again
        summaries = book.ingest(paths=[data], day=day)
        # which added nothing, closed nothing, and skipped nothing
        assert all(
            summary["added"] == [] and summary["closed"] == [] and summary["skipped"] == 0
            for summary in summaries.values()
        ), summaries
        # it reports what the sqlite file does
        assert book.report(day=day) == expected
        # a second contact list in the cluster, in a database of its own
        moved = contacts.book(
            name="cycle.moved",
            store=contacts.stores.postgres(
                name="cycle.moved.store", cluster=cluster, database="moved"
            ),
        )
        # takes the one in the sqlite file
        moved.move(source=source)
        # and reports it as well
        assert moved.report(day=day) == expected
        # remove the cluster
        book.remove()
        # which is gone
        assert not store.status()["made"], store.status()
        # and so is the folder of its socket
        assert not cluster.socket.exists(), cluster.socket
    # and whatever the outcome of the checks
    finally:
        # leave no server running; a cluster that failed a check stays for inspection
        cluster.stop()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
