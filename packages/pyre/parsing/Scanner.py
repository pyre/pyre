# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
from ..patterns import coroutine

# my superclass
from .Lexer import Lexer


# class declaration
class Scanner(metaclass=Lexer):
    """
    The input stream tokenizer
    """

    # types
    # exceptions
    from .exceptions import ParsingError, TokenizationError

    # the descriptor factory
    from .Descriptor import Descriptor as pyre_token

    # the stream wrapper
    from .InputStream import InputStream as pyre_inputStream

    # the default tokens; all scanners have these
    start = pyre_token()  # the beginning of the source
    finish = pyre_token()  # the end of the source
    whitespace = pyre_token(pattern=r"\s+")  # blanks between tokens

    # interface
    def pyre_tokenize(self, uri, stream, client):
        """
        Extract lines from {stream}, convert them into token streams and send them to {client}
        """
        # show me
        # print(' ++ pyre.parsing.Scanner:')
        # print('      uri={}'.format(uri))
        # print('      stream={}'.format(stream))
        # print('      client={}'.format(client))

        # save the source information
        self.pyre_client = client
        # build and save the input stream
        stream = self.pyre_stream = self.pyre_inputStream(uri=uri, stream=stream)
        # my tokenizer
        tokenizer = self.pyre_tokenizer

        # get the token cache
        cache = self.pyre_cache = []
        # to get things going, build a {start} token and pass it along to the {client}
        self.pyre_start()

        # nothing wrong has happened
        recovering = False
        # until something special happens
        while True:
            # go through whatever has accumulated in the cache, in the order it was found
            for item in cache:
                # faults are thrown at the client
                if isinstance(item, self.ParsingError):
                    # as errors
                    client.throw(type(item), item)
                # and tokens
                else:
                    # are sent to it
                    client.send(item)
            # flush the cache
            cache.clear()
            # try to
            try:
                # to get a token match
                match = stream.match(scanner=self, tokenizer=tokenizer)
            # if the stream ran out of text
            except StopIteration:
                # wrap up by sending a {finish} token to the client
                self.pyre_finish()
                # and terminate the loop
                break
            # if a tokenization error occurred
            except self.TokenizationError as error:
                # if this error is not part of a fault that was reported already
                if not recovering:
                    # invoke the downstream error handler
                    client.throw(self.TokenizationError, error)
                # skip past the text that could not be read, and learn whether the errors that
                # follow are part of this one
                recovering = self.pyre_recover(stream=stream)
                # and try again
                continue

            # we have match; clear the fault indicator
            recovering = False
            # lookup the name of the token
            name = match.lastgroup
            # get the token class
            factory = getattr(self, name)
            # make a token
            token = factory(lexeme=match.group(name), locator=self.pyre_stream.locator)
            # show me
            # print(token)
            # process it
            client.send(token)

        # all done
        return

    def pyre_start(self):
        """
        Indicate the beginning of scanning
        """
        # to get things going, build a {start} token
        start = self.start(locator=self.pyre_stream.locator)
        # and send it along
        self.pyre_client.send(start)
        # all done
        return

    def pyre_finish(self):
        """
        Indicate that scanning is complete
        """
        # to wrap things up, build a {finish} token
        finish = self.finish(locator=self.pyre_stream.locator)
        # and send it along
        self.pyre_client.send(finish)
        # reset my state
        self.pyre_stream = None
        self.pyre_client = None
        # all done
        return

    def pyre_pushback(self, token):
        """
        Push a token back into the token stream
        """
        # do it
        self.pyre_cache.append(token)
        # all done
        return self

    def pyre_fault(self, fault):
        """
        Queue {fault} for my client, behind the tokens that are waiting for it; this is how a
        fault found while the client is busy with a token, e.g. while it asks me to scan ahead,
        reaches it once it is free, and in the right order
        """
        # do it
        self.pyre_cache.append(fault)
        # all done
        return self

    def pyre_newline(self, stream):
        """
        Hook invoked when a new line of text is pulled from the input stream
        """
        # nothing to do by default
        return

    def pyre_recover(self, stream):
        """
        Skip past the text at the current position of {stream}, which could not be converted
        into a token, and return whether an error in the text that follows is part of the same
        fault; by default, one character is skipped, and the fault lasts until a token is found
        """
        # skip the current character
        stream.column += 1
        # and stay in recovery mode
        return True

    # helpers
    @coroutine
    def pyre_ignoreWhitespace(self, client):
        """
        Remove {whitespace} tokens from the input stream
        """
        # support for upstream error notification
        fault = None
        # for ever
        while True:
            # attempt to
            try:
                # get a token
                token = yield fault
            # if anything goes wrong
            except self.ParsingError as error:
                # forward it to my client, and hand its response upstream
                fault = client.throw(type(error), error)
                # an error carries no token to pass along, so wait for the next one
                continue
            # if it is not whitespace
            if not isinstance(token, self.whitespace):
                # pass it along
                fault = client.send(token)
        # all done
        return

    # implementation details
    # set by my meta-class
    pyre_tokens = None  # a list of my tokens
    pyre_tokenizer = None  # the compiled regex constructed out the patterns of my tokens

    # tokenizing state
    pyre_stream = None  # the stream i am reading
    pyre_client = None  # the recipient of my tokens
    pyre_cache = None  # the tokens that have been pushed back, and the faults queued with them


# end of file
