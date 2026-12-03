# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# declaration
class ServerSide:
    """
    Mix-in class for the expressions whose values only the server decides

    The server is the only judge of what an expression of SQL means, so nothing in python
    imitates it: evaluating one of these expressions in python fires a firewall on
    {pyre.db.evaluation}, and the value is unknown
    """

    # public data
    # what i compute, as the report of an evaluation names it
    meaning = "an expression of SQL"

    # interface
    def evaluate(self, *values):
        """
        Refuse to compute my value for {values}, the values of my operands, which only the server
        can do
        """
        # get the journal
        import journal

        # make a channel
        channel = journal.firewall("pyre.db.evaluation")
        # and complain
        channel.log(
            f"{self.meaning} is decided by the server, not in python; it was asked of "
            f"{', '.join(map(repr, values)) or 'nothing'}"
        )
        # the value is unknown
        return None


# end of file
