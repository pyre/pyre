# -*- makefile -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# default compilers; specify as many as necessary in the form {family} or {family/language}
platform.compilers = clang gcc/gfortran python cython node

# clean up the debug symbols compilers leave behind
#     platform.clean {stem}
platform.clean = $(1).dSYM

# the location of the system headers: the SDK the environment names, e.g. the one a conda
# compiler was built against, and otherwise the one the command line tools currently point to
platform.isysroot := $(or $(value SDKROOT),/Library/Developer/CommandLineTools/SDKs/MacOSX.sdk)

# c
platform.c.flags = -arch arm64 $($(compiler.c).compile.isysroot) $(platform.isysroot)
platform.c.ldflags := -Wl,-headerpad_max_install_names -Wl,-dead_strip_dylibs
platform.c.dll = -dynamiclib
platform.c.ext = -bundle -Wl,-undefined,dynamic_lookup
# c++
platform.c++.flags = -arch arm64 $($(compiler.c++).compile.isysroot) $(platform.isysroot)
platform.c++.ldflags := -Wl,-headerpad_max_install_names -Wl,-dead_strip_dylibs
platform.c++.dll = -dynamiclib
platform.c++.ext = -bundle -Wl,-undefined,dynamic_lookup


# end of file
