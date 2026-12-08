# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Event import Event

# the codec, which knows the spelling of the format
from .Config import Config


# the class that captures key-value bindings
class Assignment(Event):
    """
    The resting place for key-value bindings
    """

    # public data
    name = None  # my key, split into its levels
    value = None  # the value bound to it
    locator = None  # where in the source i was found

    # constants
    unset = Config.unset  # the value that leaves a trait unset
    escape = Config.escape  # the character that makes the one after it literal

    # handlers
    def bind(self, token):
        """
        Extract my value from {token}, the lines of text that follow my equal sign
        """
        # get the lines, which arrive without their comments and margins
        lines = token.lexeme
        # a value that is only the marker of an unset value
        if lines == [self.unset]:
            # leaves the trait unset
            self.value = None
            # and that's all
            return
        # a value that is only the escaped marker
        if lines == [self.escape + self.unset]:
            # is the marker itself, as text
            self.value = self.unset
            # and that's all
            return
        # anything else is text, with its escaped semicolons restored
        self.value = "\n".join(line.replace(self.escape + ";", ";") for line in lines)
        # all done
        return

    def notify(self, parent):
        """
        Tell my {parent} there is an assignment waiting
        """
        # create a configuration event
        event = self.events.Assignment(key=self.name, value=self.value, locator=self.locator)
        # hand it to my {parent} for further processing
        return parent.assignment(event=event)

    # meta-methods
    def __init__(self, token, **kwds):
        # chain up
        super().__init__(**kwds)
        # extract my name
        self.name = self.levels(name=token.lexeme)
        # save the source of the token
        self.locator = token.locator
        # all done
        return


# end of file
