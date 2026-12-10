# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


class Draft:
    """
    The text of the module of the step that would take the tables of a database to their
    declarations, for a developer to review and save as the next step of their history

    The step declares copies of the tables it changes, with the fields it needs; the operations
    the language of the server cannot express through copies, such as references, checks and
    partial indexes, are statements the declarations build now, in that language; and whatever
    needs the developer's word, such as a rename or a value for the rows there already, is a
    comment that starts with {review}
    """

    # interface
    def render(self):
        """
        Generate the lines of the module
        """
        # the module opens with its mode lines
        yield from ("# -*- python -*-", "# -*- coding: utf-8 -*-", "", "")
        # says what it is
        yield from (
            '"""',
            f"The step to version {self.version} of the tables of {self.name}",
            '"""',
        )
        # and gets the package
        yield from ("", "# support", "import pyre.db")
        # the copies of the tables
        for table in self._copies.values():
            # are classes of their own
            yield from self._copy(table=table)
        # the operations
        yield from ("", "", "# the changes, in order", "operations = (")
        # each one
        for comments, code in (
            operation for phase in self._operations.values() for operation in phase
        ):
            # with what needs the developer's word
            for comment in comments:
                # above it
                yield f"    # {comment}"
            # when there is something to run
            if code is not None:
                # it goes in the list
                yield f"    {code},"
        # close the list, and the module
        yield from (")", "", "", "# end of file")
        # all done
        return

    # meta-methods
    def __init__(self, name, version, tables, differences, sql, **kwds):
        # chain up
        super().__init__(**kwds)
        # the name of the history
        self.name = name
        # the version the step reaches
        self.version = version
        # the declarations of the tables, by name
        self.tables = {table.pyre_name: table for table in tables}
        # the generator of the statements in the language of the server
        self.sql = sql
        # the copies of the tables: the declaration and the fields and indexes each one needs
        self._copies = {}
        # the operations, each with the comments above it, by phase: what goes away first, so
        # that nothing depends on it when it goes, and then what comes, each after what it needs
        self._operations = {
            "drop indexes": [],
            "drop constraints": [],
            "drop columns": [],
            "tables": [],
            "add columns": [],
            "add constraints": [],
            "add indexes": [],
        }
        # the differences
        self._differences = tuple(differences)
        # the way to turn each kind into operations
        handlers = {
            "table": self._table,
            "column": self._column,
            "constraint": self._constraint,
            "index": self._index,
        }
        # go through the differences
        for difference in self._differences:
            # and turn each one into operations
            handlers[difference.subject](difference=difference)
        # all done
        return

    # implementation details
    def _table(self, difference):
        """
        Make the table {difference} says the database lacks
        """
        # the declaration
        table = self.tables[difference.table]
        # a table with references, checks or partial indexes
        if self._elaborate(table=table):
            # is made by the statements its declaration builds now
            sql = "\n".join(self.sql.createTable(table=table))
            # in the language of the server
            self._operations["tables"].append(
                (
                    [
                        f"review: the table {table.pyre_name} is made by the statements its"
                        f" declaration builds now, in {self.sql.dialect}"
                    ],
                    f"pyre.db.migrations.statement(sql={sql!r})",
                )
            )
            # and that's all
            return
        # the others are copied whole
        copy = self._need(table=table, fields=table.pyre_fields)
        # with their unique groups
        copy["uniques"] = list(table._pyre_uniqueKeys)
        # and their indexes
        copy["indexes"].extend(table._pyre_indexes)
        # and made from the copy
        self._operations["tables"].append(
            ([], f"pyre.db.migrations.createTable(table={table.__name__})")
        )
        # all done
        return

    def _column(self, difference):
        """
        Add, remove or report the column of {difference}
        """
        # the declaration of the table
        table = self.tables[difference.table]
        # its name in the module
        copy = table.__name__
        # a column the database lacks
        if difference.change == "missing":
            # the field
            field = self._field(table=table, name=difference.name)
            # goes in the copy
            self._need(table=table, fields=[field])
            # what needs the developer's word
            comments = []
            # a column that insists on a value, with no default and no server to assign it
            if field._notNull and field.default is None and not field._autogenerated:
                # needs one for the rows there already
                comments.append(
                    f"review: the rows there already need a value of {difference.table}.{field.name}:"
                    f" give it as fill="
                )
            # add the column
            self._operations["add columns"].append(
                (comments, f"pyre.db.migrations.addColumn(table={copy}, field={copy}.{field.name})")
            )
            # and that's all
            return
        # a column the declarations no longer have
        if difference.change == "extra":
            # the copy exists, even without fields
            self._need(table=table, fields=[])
            # the columns the database lacks in the same table
            missing = [
                each.name
                for each in self._differences
                if each.table == difference.table
                and each.subject == "column"
                and each.change == "missing"
            ]
            # may be this one, renamed
            comments = [
                f"review: if {difference.name} became {name}, rename it instead of dropping it:"
                f" pyre.db.migrations.renameColumn(table={copy}, name={difference.name!r},"
                f" field={copy}.{name})"
                for name in missing
            ]
            # drop the column
            self._operations["drop columns"].append(
                (comments, f"pyre.db.migrations.dropColumn(table={copy}, name={difference.name!r})")
            )
            # and that's all
            return
        # a column both have, described differently, which no operation changes
        self._operations["drop columns"].append(
            (
                [
                    f"review: the column {difference.table}.{difference.name} changed:"
                    f" the database holds {difference.held!r},"
                    f" the declaration makes {difference.declared!r}"
                ],
                None,
            )
        )
        # all done
        return

    def _constraint(self, difference):
        """
        Add, remove or report the constraint of {difference}
        """
        # a constraint that changed
        if difference.change == "changed":
            # is removed
            self._dropConstraint(difference=difference, description=difference.held)
            # and added again
            self._addConstraint(difference=difference, description=difference.declared)
            # and that's all
            return
        # one the database lacks
        if difference.change == "missing":
            # is added
            self._addConstraint(difference=difference, description=difference.declared)
            # and that's all
            return
        # the others are removed
        self._dropConstraint(difference=difference, description=difference.held)
        # all done
        return

    def _addConstraint(self, difference, description):
        """
        Add the constraint {description} of the table of {difference}
        """
        # the declaration of the table
        table = self.tables[difference.table]
        # its name in the module
        copy = table.__name__
        # a unique group
        if description.kind == "unique":
            # the fields, in order
            fields = [self._field(table=table, name=name) for name in description.columns]
            # go in the copy
            self._need(table=table, fields=fields)
            # the name the declaration gives the group, if any
            name = self._uniqueName(table=table, columns=description.columns)
            # the references to the fields
            references = ", ".join(f"{copy}.{field.name}" for field in fields)
            # add the group
            self._operations["add constraints"].append(
                (
                    [],
                    f"pyre.db.migrations.addUnique(table={copy}, fields=({references},),"
                    f" name={name!r})",
                )
            )
            # and that's all
            return
        # a reference or a check, in a language that can add them
        if (description.kind == "foreign" and self.sql.addsReferences) or (
            description.kind == "check" and self.sql.addsChecks
        ):
            # the constraint, by name when it has one
            constraint = (
                description.definition
                if description.name is None
                else f"CONSTRAINT {self.sql.identifier(description.name)} {description.definition}"
            )
            # the statement that adds it
            sql = f"ALTER TABLE {self.sql.identifier(table.pyre_name)} ADD {constraint};"
            # is added as it is
            self._operations["add constraints"].append(
                (
                    [f"review: the statement is in {self.sql.dialect}"],
                    f"pyre.db.migrations.statement(sql={sql!r})",
                )
            )
            # and that's all
            return
        # the rest need the developer's word
        self._operations["add constraints"].append(
            (
                [
                    f"review: the {description.kind} constraint {difference.name} of"
                    f" {difference.table} cannot be added by a step in {self.sql.dialect}:"
                    f" {description.definition}"
                ],
                None,
            )
        )
        # all done
        return

    def _dropConstraint(self, difference, description):
        """
        Remove the constraint {description} of the table of {difference}
        """
        # the declaration of the table
        table = self.tables[difference.table]
        # a constraint without a name
        if description.name is None:
            # cannot be named in a statement
            self._operations["drop constraints"].append(
                (
                    [
                        f"review: the {description.kind} constraint {difference.name} of"
                        f" {difference.table} has no name to remove it by: {description.definition}"
                    ],
                    None,
                )
            )
            # and that's all
            return
        # the others need the copy, even without fields
        self._need(table=table, fields=[])
        # and are removed by name
        self._operations["drop constraints"].append(
            (
                [],
                f"pyre.db.migrations.dropConstraint(table={table.__name__},"
                f" name={description.name!r})",
            )
        )
        # all done
        return

    def _index(self, difference):
        """
        Add or remove the index of {difference}
        """
        # an index the database holds that changed or that the declarations no longer have
        if difference.change in ("changed", "extra"):
            # the statement that removes it
            sql = f"DROP INDEX {self.sql.identifier(difference.name)};"
            # is the same in every language
            self._operations["drop indexes"].append(
                ([], f"pyre.db.migrations.statement(sql={sql!r})")
            )
        # an index that changed
        if difference.change in ("changed", "missing"):
            # the declaration of the table
            table = self.tables[difference.table]
            # find the index
            index = next(
                each
                for each in table._pyre_indexes
                if each.identifier(table=table) == difference.name
            )
            # one over some of the rows
            if index.where is not None:
                # is made by the statement the server spelled for it
                sql = f"{difference.declared.definition};"
                # in its language
                self._operations["add indexes"].append(
                    (
                        [f"review: the statement is in {self.sql.dialect}"],
                        f"pyre.db.migrations.statement(sql={sql!r})",
                    )
                )
                # and that's all
                return
            # the others are declared by the copy
            copy = self._need(table=table, fields=index.fields)
            # along with the index
            copy["indexes"].append(index)
            # and made from it
            self._operations["add indexes"].append(
                (
                    [],
                    f"pyre.db.migrations.createIndex(table={table.__name__},"
                    f" name={difference.name!r})",
                )
            )
        # all done
        return

    def _copy(self, table):
        """
        Generate the lines of the copy of {table}, with the fields and the indexes it needs
        """
        # the declaration
        declaration = table["table"]
        # its name
        name = declaration.__name__
        # the class, set apart from what comes before it
        yield from ("", "", f"# {declaration.pyre_name}, as far as this step needs it")
        # names the table
        yield f'class {name}(pyre.db.table, id="{declaration.pyre_name}"):'
        # and says what it is
        yield from ('    """', f"    {declaration.pyre_name}, as this step leaves it", '    """')
        # its fields, in the order of the declaration
        fields = [field for field in declaration.pyre_fields if field in table["fields"]]
        # set apart from the docstring
        yield ""
        # each one
        for field in fields:
            # is a line, and its documentation another
            yield f"    {field.name} = {self._render(field=field)}"
            # when it has some
            if field.doc:
                # under it
                yield f"    {field.name}.doc = {field.doc!r}"
        # its unique groups
        for group, label in table["uniques"]:
            # are declared after it, by the references to their fields
            references = ", ".join(f"{name}.{field.name}" for field in group)
            # each one on a line of its own
            yield from ("", f"{name}.pyre_unique({references}, name={label!r})")
        # and so are its indexes
        for index in table["indexes"]:
            # names its fields
            references = ", ".join(f"{name}.{field.name}" for field in index.fields)
            # on a line of its own
            yield from (
                "",
                f"{name}.pyre_index({references}, unique={index.unique!r},"
                f" name={index.identifier(table=declaration)!r})",
            )
        # all done
        return

    def _render(self, field):
        """
        Spell the declaration of {field} in python
        """
        # the name of its type
        kind = type(field).__name__
        # the arguments of the type
        arguments = []
        # text of bounded length
        if kind == "str" and field.maxlen is not None:
            # says how long
            arguments.append(f"maxlen={field.maxlen!r}")
        # numbers of a given size
        if kind in ("int", "float") and field.bits is not None:
            # say how many bits
            arguments.append(f"bits={field.bits!r}")
        # fixed point numbers
        if kind == "decimal":
            # say how many digits, and how many after the point
            arguments.append(f"precision={field.precision!r}, scale={field.scale!r}")
        # times and moments
        if kind in ("time", "timestamp") and field.timezone:
            # say whether they know their zone
            arguments.append("timezone=True")
        # arrays
        if kind == "array":
            # say what their entries are, and their rank
            arguments.append(f"schema=pyre.db.{type(field.schema).__name__}(), rank={field.rank!r}")
        # a default the server does not assign
        if field.default is not None and not field._autogenerated:
            # is spelled as python spells it
            arguments.append(f"default={field.default!r}")
        # the declaration
        text = f"pyre.db.{kind}({', '.join(arguments)})"
        # a column whose values the server assigns
        if field._autogenerated:
            # says so, along with whether a row may bring its own
            text += f".autogenerated(supplied={bool(field._supplied)!r})"
        # documents kept as they were written
        if kind == "json" and field._verbatim:
            # say so
            text += ".verbatim()"
        # and those read as text
        if kind == "json" and field._asText:
            # say so
            text += ".asText()"
        # the key
        if field._primary:
            # says so
            text += ".primary()"
        # a column whose values are unique
        if field._unique:
            # says so
            text += ".unique()"
        # and one that insists on a value
        if field._notNull and not field._primary:
            # says so
            text += ".notNull()"
        # all done
        return text

    def _need(self, table, fields):
        """
        Make sure the copy of {table} has {fields}, and hand it back
        """
        # the copy, made on first use
        copy = self._copies.setdefault(
            table.pyre_name, {"table": table, "fields": [], "uniques": [], "indexes": []}
        )
        # add the fields it lacks
        for field in fields:
            # one at a time
            if field not in copy["fields"]:
                # in the order they are needed
                copy["fields"].append(field)
        # hand it back
        return copy

    def _field(self, table, name):
        """
        Find the field {name} of {table}
        """
        # go through its fields
        return next(field for field in table.pyre_fields if field.name == name)

    def _uniqueName(self, table, columns):
        """
        The name {table} gives its unique group of {columns}; {None} when it leaves it to the
        server
        """
        # go through its groups
        for group, name in table._pyre_uniqueKeys:
            # and when one covers the columns, in order
            if tuple(field.name for field in group) == tuple(columns):
                # hand back its name
                return name
        # otherwise, there is none
        return None

    def _elaborate(self, table):
        """
        Decide whether {table} declares what a copy cannot carry: a key over several fields,
        references, checks, or indexes over some of the rows
        """
        # a key over several fields
        if table._pyre_primaryKeys:
            # is
            return True
        # references of the columns
        if any(field._foreign for field in table.pyre_fields):
            # are
            return True
        # and of the table
        if table._pyre_foreignKeys:
            # are
            return True
        # and so are checks
        if table._pyre_constraints:
            # of any kind
            return True
        # and indexes over some of the rows
        return any(index.where is not None for index in table._pyre_indexes)


# end of file
