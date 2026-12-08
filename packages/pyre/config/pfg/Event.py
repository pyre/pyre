# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# the base class for all configuration event handlers
class Event:
    """
    The abstract base class for all configuration event handlers
    """

    # constants
    scopeSeparator = "."  # separates the levels of a name
    fragmentSeparator = "#"  # separates the family of a section from its name

    # pull the configuration event types
    from .. import events

    # public data
    problems = None  # what is wrong with the text i was built from, for the parser to report

    # interface
    def notify(self, parent):
        """
        Invoked when configuration data gathering is done for the active node and it is time to
        delegate any further processing to the containing node
        """
        # abstract
        raise NotImplementedError(f"class {type(self).__name__!r} must implement 'notify'")

    def levels(self, name):
        """
        Split {name} into its levels; a level that is empty, or that holds a character that
        cannot be seen, is filed with my problems
        """
        # split the name on the scope separator and trim each level
        levels = [level.strip() for level in name.split(self.scopeSeparator)]
        # if any of them is empty
        if "" in levels:
            # the name cannot be placed in the configuration store
            self.problems.append(f"the name {name.strip()!r} has an empty part")
        # if any of them holds a character that cannot be seen, such as a byte order mark or a
        # space of zero width
        elif not all(level.isprintable() for level in levels):
            # the name could never be typed again to look the setting up
            self.problems.append(f"the name {name.strip()!r} holds a character that can't be seen")
        # hand off the levels
        return levels

    # meta-methods
    def __init__(self, **kwds):
        # chain up
        super().__init__(**kwds)
        # start with nothing wrong
        self.problems = []
        # all done
        return


# end of file
