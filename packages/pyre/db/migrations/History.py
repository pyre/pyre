# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import datetime

# my exceptions
from .. import exceptions

# the record of the versions a database holds
from .Version import Version

# the ways a database differs from its declarations
from .Difference import Difference

# and the step that would close the gap
from .Draft import Draft


class History:
    """
    The tables of a database as their declarations stand now, under a name, with the steps that
    took them there from their first version
    """

    # interface
    @property
    def version(self):
        """
        The version of my declarations: that of my last step, or the first one when i have none
        """
        # easy enough
        return max(self.steps, default=1)

    def stamp(self, server, version=None):
        """
        Record in the database of {server} that my tables are at {version}, my own unless it is
        given
        """
        # the version
        version = self.version if version is None else version
        # make the record, unless it is there
        server.createTable(table=Version, existOk=True)
        # and replace what it says about me
        server.insert(
            Version.pyre_immutable(
                history=self.name,
                version=version,
                reached=datetime.datetime.now(tz=datetime.timezone.utc),
            ),
            existing="replace",
            key=(Version.history,),
        )
        # hand back the version
        return version

    def recorded(self, server):
        """
        The version of my tables the database of {server} records; {None} when it records none
        """
        # a database without the record
        if server.describe(table=Version) is None:
            # records nothing
            return None
        # go through the record
        for row in server.select(Version):
            # and when it speaks of me
            if row.history == self.name:
                # hand back my version
                return row.version
        # otherwise, there is none
        return None

    def pending(self, server):
        """
        The versions the tables in the database of {server} are missing, in order; a database
        that records no version of them, or one past mine, cannot be taken anywhere
        """
        # the version the database records
        recorded = self.recorded(server=server)
        # a database that records none
        if recorded is None:
            # cannot be migrated
            raise exceptions.VersionError(
                diagnostic=f"the database records no version of the tables of {self.name}"
            )
        # one past mine
        if recorded > self.version:
            # cannot be either
            raise exceptions.VersionError(
                diagnostic=(
                    f"the tables of {self.name} are at version {recorded}, past {self.version},"
                    f" the last version their declarations reach"
                )
            )
        # the others miss the versions after theirs
        return tuple(range(recorded + 1, self.version + 1))

    def migrate(self, server):
        """
        Take my tables in the database of {server} from the version it records to mine, one
        step at a time, each in a transaction of its own along with the record of the version it
        reaches; hand back the versions reached
        """
        # the versions reached
        reached = []
        # go through the missing versions
        for version in self.pending(server=server):
            # in a transaction of their own
            with server:
                # run each operation of the step
                for operation in self.steps[version]:
                    # in order
                    operation.run(server=server)
                # and record the version it reaches
                self.stamp(server=server, version=version)
            # once the transaction is in, the version is reached
            reached.append(version)
        # hand them back
        return tuple(reached)

    def differences(self, server):
        """
        Compare my tables as their declarations would make them with what the database of
        {server} holds, and hand back the ways they differ
        """
        # describe the tables as the database holds them
        held = {table.pyre_name: server.describe(table=table) for table in self.tables}
        # borrow a place for tables that vanish
        with server.scratch() as scratch:
            # make my tables there, in order
            for table in self.tables:
                # as they are declared
                scratch.createTable(table=table)
            # and describe them
            declared = {table.pyre_name: scratch.describe(table=table) for table in self.tables}
        # the ways they differ
        found = []
        # go through my tables
        for table in self.tables:
            # the name of the table
            name = table.pyre_name
            # how its declaration would make it
            mine = declared[name]
            # and how the database holds it
            theirs = held[name]
            # a table the database does not hold
            if theirs is None:
                # differs as a whole
                found.append(
                    Difference(
                        table=name, subject="table", name=name, change="missing", declared=mine
                    )
                )
                # and that is all there is to say about it
                continue
            # the others differ by their columns
            found.extend(
                self._compare(
                    table=name,
                    subject="column",
                    declared={column.name: column for column in mine.columns},
                    held={column.name: column for column in theirs.columns},
                )
            )
            # their constraints
            found.extend(
                self._compare(
                    table=name,
                    subject="constraint",
                    declared={self._constraint(each): each for each in mine.constraints},
                    held={self._constraint(each): each for each in theirs.constraints},
                )
            )
            # and their indexes
            found.extend(
                self._compare(
                    table=name,
                    subject="index",
                    declared={index.name: index for index in mine.indexes},
                    held={index.name: index for index in theirs.indexes},
                )
            )
        # hand them over
        return found

    def draft(self, server):
        """
        Write the module of the step that would take my tables in the database of {server} to
        their declarations, for a developer to review and save as my next step
        """
        # compare the database with my declarations
        differences = self.differences(server=server)
        # and draft the step that closes the gap
        draft = Draft(
            name=self.name,
            version=self.version + 1,
            tables=self.tables,
            differences=differences,
            sql=server.sql,
        )
        # put the module together
        return "\n".join(draft.render()) + "\n"

    def adopt(self, server):
        """
        Record my version in the database of {server}, which holds my tables as their
        declarations would make them but records no version of them; hand back the version
        """
        # the version the database records
        recorded = self.recorded(server=server)
        # a database that records one
        if recorded is not None:
            # is under my history already
            raise exceptions.VersionError(
                diagnostic=(
                    f"the database records version {recorded} of the tables of {self.name}"
                    f" already"
                )
            )
        # the ways the database differs from my declarations
        differences = self.differences(server=server)
        # a database that differs
        if differences:
            # in so many ways
            ways = "1 way" if len(differences) == 1 else f"{len(differences)} ways"
            # cannot take my version
            raise exceptions.VersionError(
                diagnostic=(
                    f"the tables of {self.name} in the database differ from their declarations"
                    f" in {ways}"
                )
            )
        # the others record it
        return self.stamp(server=server)

    # implementation details
    def _compare(self, table, subject, declared, held):
        """
        Generate the ways {declared} and {held}, the descriptions of the {subject}s of {table}
        by name, differ
        """
        # go through the declarations
        for name, description in declared.items():
            # the description of the database
            theirs = held.get(name)
            # one that is missing
            if theirs is None:
                # differs
                yield Difference(
                    table=table, subject=subject, name=name, change="missing", declared=description
                )
            # one that is there, but described differently
            elif theirs != description:
                # differs too
                yield Difference(
                    table=table,
                    subject=subject,
                    name=name,
                    change="changed",
                    declared=description,
                    held=theirs,
                )
        # go through what the database holds
        for name, description in held.items():
            # and when the declarations have no such thing
            if name not in declared:
                # it differs
                yield Difference(
                    table=table, subject=subject, name=name, change="extra", held=description
                )
        # all done
        return

    def _constraint(self, constraint):
        """
        The name {constraint} goes by: its own, or its kind and its columns when the server keeps
        no name for it
        """
        # a constraint with a name
        if constraint.name is not None:
            # goes by it
            return constraint.name
        # the others go by their kind and their columns
        return f"{constraint.kind} ({', '.join(constraint.columns)})"

    # meta-methods
    def __init__(self, name, tables, steps=None, **kwds):
        # chain up
        super().__init__(**kwds)
        # my name, which my record goes by
        self.name = name
        # my tables, in the order they are made
        self.tables = tuple(tables)
        # and my steps, the operations that reach each version from the one before it
        self.steps = {} if steps is None else dict(steps)
        # the versions they reach run from the second to my last, with no gaps
        expected = set(range(2, max(self.steps, default=1) + 1))
        # a history with a gap
        if set(self.steps) != expected:
            # is a mistake in the code that declares it
            import journal

            # what is wrong
            complaint = (
                f"the steps of the history {name!r} reach the versions {sorted(self.steps)},"
                f" not every version from 2 to {max(self.steps)}"
            )
            # make a channel
            channel = journal.firewall("pyre.db.migrations")
            # and complain
            channel.log(complaint)
            # past the complaint, a history with a gap cannot take a database anywhere
            raise exceptions.InterfaceError(diagnostic=complaint)
        # all done
        return


# end of file
