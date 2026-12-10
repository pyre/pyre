# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import time

# support
from .. import primitives

# superclass
from .Filesystem import Filesystem


# the file system factory
class EarthAccess(Filesystem):
    """
    A filesystem built out of the granules that match a query of the NASA common metadata
    repository, as answered by the {earthaccess} package

    This is an instance of a query backed filesystem: a tree whose contents are the records a
    query answers, rather than the entries of a directory. Such a filesystem has three parts.
    An {engine} runs the query and hands back the page of records, along with the number of
    matches the source knows of in all. A {layout} places each record on the tree by naming
    the folders that lead to it and the leaf that stands for it, so the hierarchy is imposed
    on a flat page rather than read from the source. A description turns a record into the
    metadata of its leaf. The page is the unit of freshness: a discovery at the root re-runs
    the query and rebuilds the tree, keeping the nodes of the records that are still on the
    page so that clients holding on to them see the update, while a discovery anywhere below
    the root is answered from the page in hand, since the query fetches the page as a whole.

    Of the three parts, only the defaults are specific to the common metadata repository: the
    engine drives the {earthaccess} query builder, and the description reads the UMM record
    shape. The machinery of the tree is general. When a second source of this kind appears,
    e.g. a STAC catalog or a database query rendered as a tree, the general machinery should
    move to a base class and this class should become the flavor that supplies the repository
    specific defaults, the way the local and s3 flavors sit under {Filesystem}.
    """

    # types
    # the metadata of my leaves
    from .InfoGranule import InfoGranule

    # exceptions
    from .exceptions import DirectoryListingError, SearchError

    # public data
    # the number of granules the catalog reports for my query, as of the last sync
    hits = None
    # the kinds of the links of a catalog record that lead to the payload of its granule
    payloadTypes = ("GET DATA", "GET DATA VIA DIRECT ACCESS")

    # interface
    def discover(self, root=None, levels=0, **kwds):
        """
        Fill the tree at {root} with the granules that match my query

        A discovery at the root re-runs the query and rebuilds the whole tree, keeping the nodes
        of the granules that are still on the page and dropping the rest. A discovery at any
        other folder is answered from the page in hand, since the query fetches the page as a
        whole; the page is fetched first if there has never been one.
        """
        # establish the starting point
        root = self if root is None else root
        # if it's not a folder
        if not root.isFolder:
            # complain
            raise self.DirectoryListingError(uri=root.uri, error="not a folder")
        # if the request is for a folder below the root and the page has been fetched before
        if root is not self and self.info(node=self).sync is not None:
            # the page in hand already answers it
            return root
        # otherwise, bring the page current
        self._sync()
        # and hand back the starting point
        return root

    # metamethods
    def __init__(self, query, count=None, layout=None, engine=None, **kwds):
        # the root of the tree is a virtual location
        metadata = self.metadata(uri=primitives.path("/"))
        # chain up
        super().__init__(metadata=metadata, **kwds)
        # save the query parameters
        self.query = dict(query)
        # the cap on the size of the page; {None} fetches every match
        self.count = count
        # the strategy that places a granule on the tree
        self.layout = self.flat if layout is None else layout
        # and the strategy that runs the query
        self.engine = self.cmr if engine is None else engine
        # all done
        return

    # implementation details
    def _sync(self):
        """
        Run my query and rebuild my tree out of the page it answers
        """
        # run the query
        hits, page = self.engine(query=self.query, count=self.count)
        # record the number of matches the catalog reports
        self.hits = hits
        # make a timestamp for this sync
        timestamp = time.gmtime()
        # place every granule on the page at the location the layout picks for it
        live = {primitives.path("/", *self.layout(granule=granule)): granule for granule in page}
        # drop every granule that is no longer on the page
        self._prune(folder=self, live=live)
        # go through the granules on the page
        for path, granule in live.items():
            # build the metadata of the granule
            metadata = self._describe(granule=granule, uri=path, timestamp=timestamp)
            # attempt to
            try:
                # find the node of a granule that survived from the previous page
                node = self._retrieve(uri=path)
            # if it is a newcomer
            except self.NotFoundError:
                # make the folders that lead to it, stamped with this sync
                folder = self._mkfolders(path=path.parent, timestamp=timestamp)
                # make a node for it
                node = folder.node()
                # and hang it on the tree with its metadata
                folder._insert(node=node, uri=primitives.path(path.name), metadata=metadata)
            # if it is a survivor
            else:
                # refresh its metadata, keeping the node itself so that clients that hold on to
                # it see the update
                self.vnodes[node] = metadata
        # stamp my root with the time of this sync
        self.info(node=self).sync = timestamp
        # all done
        return

    def _prune(self, folder, live):
        """
        Drop every granule in {folder} that is not among the {live} paths, and every folder
        that is left empty
        """
        # go through the contents of the folder, on a copy since the contents change
        for name, node in list(folder.contents.items()):
            # if the node is a folder
            if node.isFolder:
                # prune its contents
                self._prune(folder=node, live=live)
                # if anything survived
                if node.contents:
                    # leave it alone
                    continue
            # if the node is a granule that is still on the page
            elif node.uri in live:
                # leave it alone
                continue
            # anything else has vanished; forget its metadata
            del self.vnodes[node]
            # and detach it from its folder
            del folder.contents[name]
        # all done
        return

    def _mkfolders(self, path, timestamp):
        """
        Find or make the folders along {path} and stamp the new ones with {timestamp}
        """
        # start at the root
        folder = self
        # go through the levels of the path
        for name in path.names:
            # look for the folder at this level
            child = folder.contents.get(name)
            # if it is not there
            if child is None:
                # make it
                child = folder.folder()
                # hang it on the tree
                folder[name] = child
                # and stamp it with the time it was made
                self.info(node=child).sync = timestamp
            # descend
            folder = child
        # hand back the folder at the end of the path
        return folder

    def _describe(self, granule, uri, timestamp):
        """
        Build the metadata of {granule} out of its catalog record
        """
        # get the descriptive part of the record
        umm = granule.get("umm", {})
        # the payload description
        payload = umm.get("DataGranule", {})
        # add up the sizes of the files that make up the payload
        size = sum(
            int(entry.get("SizeInBytes", 0))
            for entry in payload.get("ArchiveAndDistributionInformation", [])
        )
        # collect the links to the payload, by the scheme of the route that reaches it: the
        # repository marks those that go through the data center as {GET DATA}, and those that
        # go straight to its storage as {GET DATA VIA DIRECT ACCESS}
        links = {}
        # go through the links of the record
        for entry in umm.get("RelatedUrls", []):
            # skip the ones that lead to anything other than the payload
            if entry.get("Type") not in self.payloadTypes:
                # such as browse images and metadata
                continue
            # get the location
            url = entry["URL"]
            # and file it under its scheme
            links.setdefault(primitives.uri.parse(url).scheme, []).append(url)
        # get the acquisition time range
        window = umm.get("TemporalExtent", {}).get("RangeDateTime", {})
        # build the metadata and return it
        return self.InfoGranule(
            uri=uri,
            sync=timestamp,
            record=granule,
            size=size,
            links=links,
            begin=window.get("BeginningDateTime"),
            end=window.get("EndingDateTime"),
        )

    # the default strategies
    @staticmethod
    def flat(granule):
        """
        Place {granule} at the root of the tree, under its catalog name
        """
        # the catalog name is the leaf name; there are no folders
        return (granule["meta"]["native-id"],)

    @classmethod
    def cmr(cls, query, count):
        """
        Run {query} against the common metadata repository through {earthaccess} and hand back
        the number of matches along with a page of at most {count} of them
        """
        # get the package
        import earthaccess

        # get the authentication state
        auth = earthaccess.__auth__
        # make a query builder, logged in when the session is
        builder = (
            earthaccess.DataGranulesQuery(auth)
            if auth.authenticated
            else earthaccess.DataGranulesQuery()
        )
        # attempt to
        try:
            # load the query parameters
            search = builder.parameters(**query)
            # count the matches
            hits = search.hits()
            # and fetch the page
            page = search.get(count) if count is not None else search.get_all()
        # if the parameters do not form a query, the repository refuses it, or the connection to
        # the repository fails, which the transport reports as an error of the operating system
        except (ValueError, TypeError, RuntimeError, OSError) as error:
            # complain
            raise cls.SearchError(uri=query, error=error)
        # hand back what the catalog said
        return hits, page


# end of file
