#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that a request for a file document that names a folder of the application's private
filesystem is answered with {NotFound}, however the folder is spelled
"""

# the framework
import pyre

# the document under test, and the responses it raises
from pyre.http import documents, responses


# a stand-in for the server; the documents consult it for its {name} and its {responses}
class Server:
    """
    The minimal server surface a document needs
    """

    # the identification string the responses stamp into their headers
    name = "pyre/test"
    # the responses a document raises
    responses = responses


# a stand-in for the application, with a private filesystem that holds a folder
class Application:
    """
    The minimal application surface a file document needs
    """

    # metamethods
    def __init__(self, **kwds):
        # chain up
        super().__init__(**kwds)
        # my private filesystem
        self.pfs = pyre.filesystem.virtual()
        # with a folder of graphics
        self.pfs["graphics"] = self.pfs.folder()
        # all done
        return


def test():
    # the server
    server = Server()
    # and the application
    application = Application()
    # ask for the folder, by its name and as the current directory within it
    for uri in ("graphics", "graphics/."):
        # a document for it
        document = documents.File(uri=uri, application=application, server=server)
        # attempt to
        try:
            # render it
            document.render(server=server)
            # which must fail
            assert False, f"'{uri}' was served"
        # with the response that says there is no such document
        except responses.NotFound:
            # as it should
            pass

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
