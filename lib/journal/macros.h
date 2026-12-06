// -*- c++ -*-
// -*- coding: utf-8 -*-
//
// michael a.g. aïvázis <michael.aivazis@para-sim.com>
// (c) 1998-2026 all rights reserved

// code guard
#pragma once


// define __HERE__, which has to be a preprocessor macro; it is how c and fortran clients pass
// their location to the journal, while c++ clients use {here()}, which gets it from the compiler

// the location of the caller
#define __HERE__ __FILE__, __LINE__, __func__
// how the c and fortran entry points declare that location and pass it along
#define __HERE_ARGS__ filename, lineno, funcname
#define __HERE_DECL__ const char *filename, long lineno, const char *funcname


// end of file
