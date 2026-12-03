# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import journal
import contacts


# the loading of contacts
class Load(contacts.shells.command, family="contacts.cli.load"):
    """
    Load contacts from the csv files named on the command line, and from the csv files in the
    folders named there; each file is named after the table its rows go to
    """

    # user configurable state
    # the contact list
    book = contacts.protocols.book()
    book.doc = "the contact list"

    # interface
    @contacts.export
    def main(self, plexus, argv, **kwds) -> int:
        """
        Load the files and folders in {argv}, and summarize what each file changed
        """
        # the files and folders to load
        paths = tuple(argv)
        # if there are none
        if not paths:
            # make a channel
            channel = journal.error("contacts.ingest")
            # say what is wrong
            channel.log("there are no files to load")
            # and bail
            return 1
        # load the files; a row that cannot be loaded is reported, and whether the load goes on
        # is the user's choice, which the configuration of the application makes
        summaries = self.book.ingest(paths=paths)
        # make a channel
        channel = journal.info("contacts.ingest")
        # go through the files
        for path, summary in summaries.items():
            # and say what each one changed
            channel.line(
                f"{path}: "
                f"{summary['written']} written, "
                f"{len(summary['added'])} added, "
                f"{len(summary['closed'])} lapsed, "
                f"{summary['kept']} unchanged, "
                f"{summary['skipped']} skipped"
            )
        # flush
        channel.log()
        # the load succeeded if no row was skipped
        return 0 if all(summary["skipped"] == 0 for summary in summaries.values()) else 1


# end of file
