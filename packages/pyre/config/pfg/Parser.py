# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import journal
import pyre.parsing
import pyre.tracking
import pyre.patterns


# the parser
class Parser(pyre.parsing.parser):
    """
    A simple parser for {pfg} files

    This parser understands a file format that uses whitespace to capture the hierarchical
    structure of the input: a section holds the lines indented below it, and ends at the first
    line at or above its own level, whether or not it holds anything
    """

    # the configuration object model
    from .Assignment import Assignment
    from .Configuration import Configuration
    from .Section import Section

    # interface
    def parse(self, uri, stream, locator):
        """
        Harvest the configuration events in {stream}
        """
        # reset the stack of open containers
        self.context = [self.Configuration()]
        # and the list of errors
        self.errors = []
        # no line has been refused yet
        self.faultyLines = set()
        self.refused = False
        # no blocks are open
        self.blocks = []
        # and no section is waiting for its block
        self.opening = None

        # set up my processor
        processor = self.processor(locator=locator)
        # tokenize the {stream}
        self.scanner.pyre_tokenize(uri=uri, stream=stream, client=processor)

        # every section closes by the end of the source, so only the top level container is left
        if len(self.context) != 1:
            # if not, the parser has lost track of the structure; make a channel
            channel = journal.firewall("pyre.config.pfg")
            # say where
            channel.line(f"while parsing '{uri}'")
            # and what
            channel.line(f"{len(self.context) - 1} section(s) were left open")
            # and flush
            channel.log()
            # the structure of the source is unknown, so it is refused
            error = self.ParsingError(
                description="i lost track of the sections in this file", locator=locator
            )
            # by filing an error
            self.errors.append(error)

        # get the top level event container
        configuration = self.context[0]
        # return the harvested events
        yield from configuration.events()
        # all done
        return

    # meta methods
    def __init__(self, **kwds):
        # chain up
        super().__init__(**kwds)

        # get my scanner
        scanner = self.scanner
        # build the production table
        self.productions = {
            # the ignorables
            scanner.start: self.ignore,
            scanner.comment: self.ignore,
            scanner.whitespace: self.ignore,
            # the end of the source
            scanner.finish: self.finish,
            # hierarchy
            scanner.push: self.push,
            scanner.pop: self.pop,
            # context specifier
            scanner.section: self.section,
            # assignments
            scanner.assignment: self.assignment,
            scanner.cdata: self.value,
        }

        # all done
        return

    # implementation details
    @pyre.patterns.coroutine
    def processor(self, locator):
        """
        Receive tokens from the scanner and handle them
        """
        # for ever
        while True:
            # attempt to
            try:
                # get a token
                token = yield
            # if anything goes wrong
            except self.ParsingError as error:
                # file the error against the line it is about
                self.record(error=error, line=error.locator.line)
                # and move on
                continue

            # if we retrieved a well formed token, attempt to
            try:
                # look up the relevant production based on this terminal
                production = self.productions[type(token)]
            # if i don't have a production for this token
            except KeyError:
                # it must be a syntax error; build a locator
                loc = pyre.tracking.chain(this=token.locator, next=locator)
                # and an error
                error = self.SyntaxError(token=token, locator=loc)
                # file it against the line of the token
                self.record(error=error, line=token.locator.line)
                # move on
                continue
            # if all goes well, invoke the production
            production(token=token)
        # all done
        return

    def ignore(self, **kwds):
        """
        Do nothing
        """
        # there is nothing to do here
        return

    def finish(self, token):
        """
        Process the end of the source
        """
        # a section that is still waiting for its block holds nothing
        self.settle()
        # all done
        return

    def section(self, token):
        """
        Process a section fragment and use it to specify the assignment context
        """
        # a section that is still waiting for its block holds nothing
        self.settle()
        # this line was read
        self.refused = False
        # make a new section
        section = self.Section(token)
        # report anything wrong with its name
        self.complain(node=section, token=token)
        # push on the stack
        self.context.append(section)
        # its contents are in the block that opens next
        self.opening = section
        # all done
        return

    def assignment(self, token):
        """
        Process a key assignment
        """
        # a section that is still waiting for its block holds nothing
        self.settle()
        # this line was read
        self.refused = False
        # make a new assignment handler
        assignment = self.Assignment(token)
        # report anything wrong with its key
        self.complain(node=assignment, token=token)
        # push it on the stack
        self.context.append(assignment)
        # collect the value
        self.scanner.pyre_cdata()
        # all done
        return

    def value(self, token):
        """
        Process the value portion of an assignment
        """
        # pop the assignment off the stack
        assignment = self.context.pop()
        # bind the value
        assignment.bind(token)
        # grab the parent context
        parent = self.context[-1]
        # and tell the assignment its processing is finished
        assignment.notify(parent=parent)
        # all done
        return

    def push(self, token):
        """
        Process the opening of a block, which holds the contents of the section declared right
        before it
        """
        # the block belongs to the section waiting for it, if there is one
        legitimate = self.opening is not None
        # either way, that section is not waiting any more
        self.opening = None
        # remember what kind of block this is, so i know what its closing means
        self.blocks.append(legitimate)
        # if the block belongs to a section
        if legitimate:
            # all is well
            return
        # if it follows a line that was refused, it is part of that fault, which is reported
        if self.refused:
            # already
            return
        # otherwise, the text is indented with no section to hold it; build an error
        error = self.IndentationError(
            description="this line is indented, but i couldn't find a section that can contain it",
            locator=token.locator,
        )
        # and file it against the line of the block
        self.record(error=error, line=token.locator.line)
        # all done
        return

    def pop(self, token):
        """
        Process the closing of a block
        """
        # a section that is still waiting for its block holds nothing
        self.settle()
        # if the block was opened with no section to hold it
        if not self.blocks.pop():
            # there is no section to close
            return
        # otherwise, close the section that holds it
        self.close()
        # all done
        return

    def settle(self):
        """
        Close the section that is waiting for its block, if there is one, since the line that
        follows it is not indented below it
        """
        # get the section
        section = self.opening
        # if there isn't one
        if section is None:
            # there is nothing to do
            return
        # it is not waiting any more
        self.opening = None
        # and it is complete
        self.close()
        # all done
        return

    def close(self):
        """
        Close the section on top of the stack
        """
        # get the current section
        section = self.context.pop()
        # and its parent
        parent = self.context[-1]
        # introduce them to each other
        section.notify(parent=parent)
        # all done
        return

    def complain(self, node, token):
        """
        File the problems {node} found with {token}, the text it was built from
        """
        # go through the problems
        for problem in node.problems:
            # build an error for each one
            error = self.ParsingError(description=problem, locator=token.locator)
            # and file it against the line of the token
            self.record(error=error, line=token.locator.line)
        # all done
        return

    def record(self, error, line):
        """
        File {error}, unless {line}, the line it is about, has been refused already; a line is
        refused for one reason, so the errors that follow from the first one are left out
        """
        # whatever the error, the line it is on was refused
        self.refused = True
        # if the line has an error already
        if line in self.faultyLines:
            # leave this one out
            return
        # otherwise, mark the line
        self.faultyLines.add(line)
        # and save the error
        self.errors.append(error)
        # all done
        return

    def handleError(self, description, locator):
        """
        File an error with the given {description} at {locator}
        """
        # build a parsing error with the given {description} and {locator}
        error = self.ParsingError(description=description, locator=locator)
        # and file it against the line of the {locator}
        self.record(error=error, line=locator.line)
        # all done
        return

    # private types
    from .Scanner import Scanner as lexer  # my superclass uses this to instantiate my scanner

    # private data
    errors = None  # the list of parsing and lexing errors
    faultyLines = None  # the lines that have an error filed against them
    refused = False  # whether the last line that carried structure was refused
    blocks = None  # for each open block, whether it holds the contents of a section
    opening = None  # the section waiting for the block with its contents
    productions = None  # the table of token handlers
    configuration = None  # the list of configuration events harvested from the input source


# end of file
