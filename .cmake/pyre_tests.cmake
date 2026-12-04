# -*- cmake -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# openmpi refuses to bind more ranks than the node has cores, even when the hostfile grants the
# slots; {--bind-to none} turns cpu binding off so a core-starved runner (e.g. CI) can place the
# -np 7/8 cases. it is openmpi-specific — {mpich} and other flavors reject it — so it is opt-in: a
# build that knows it runs openmpi turns it on with {-DPYRE_MPI_OVERSUBSCRIBE=ON}. this mirrors the
# flavor-gated flag in .mm/pyre-mpi.{lib,pkg}.tests, which keys off the declared {mpi.flavor}
option(PYRE_MPI_OVERSUBSCRIBE "add --bind-to none so openmpi can place more ranks than cores" OFF)
set(PYRE_MPIEXEC_BIND "")
if(PYRE_MPI_OVERSUBSCRIBE)
  set(PYRE_MPIEXEC_BIND --bind-to none)
endif()


# test drivers exist to check, so they keep their asserts in every configuration: they compile
# with {DEBUG}, as mm compiles its test drivers, and undo the {NDEBUG} that the {Release} and
# {RelWithDebInfo} configurations put in the compiler flags; the target options follow those
# flags on the command line, so the {-UNDEBUG} has the last word
function(pyre_test_checks target)
  # turn the developer checks on
  target_compile_definitions(${target} PRIVATE DEBUG)
  # and take back the {NDEBUG} of the release configurations
  target_compile_options(${target} PRIVATE -UNDEBUG)

  # all done
endfunction()


# generate a unique test case name that incorporate the command line arguments
# adapted from code by @rtburns-jpl
function(pyre_test_testcase testcase testfile)
  # the test case stem is its path with path separators replaced by dots
  string(REPLACE "/" "." stem ${testfile})

  # initialize the command line argument pile
  set(args "")
  # if there are command line arguments
  if(ARGN)
    # mangle them
    string(REPLACE ";" "_"  args "_${ARGN}")
  endif()

  # assemble the test name and hand it off
  set(${testcase} "${stem}${args}" PARENT_SCOPE)

  # all done
endfunction()


# attach {setup} and {cleanup} fixtures to a test case
# N.B.: the signature may look backwards, but the {testfile} command line arguments are in
# ${ARGN} so it seemed simpler this way
function(pyre_test_testcase_shell_fixture setup cleanup testfile)
  # generate the name of the testcase
  pyre_test_testcase(testname ${testfile} ${ARGN})

  # get the relative path to the test case local directory so we can set the working dir
  get_filename_component(dir ${testfile} DIRECTORY)

  # create the setup test case
  add_test(NAME ${testname}.setup COMMAND
    ${BASH_PROGRAM} -c "${setup}"
    )
  # specify the required working directory
  set_property(TEST ${testname}.setup PROPERTY
    WORKING_DIRECTORY ${PROJECT_SOURCE_DIR}/${dir}
    )
  # register it as the setup of a fixture
  set_property(TEST ${testname}.setup PROPERTY
    FIXTURES_SETUP ${testname}.fixture
    )

  # create the cleanup test case
  add_test(NAME ${testname}.cleanup COMMAND
    ${BASH_PROGRAM} -c "${cleanup}"
    )
  # specify the required working directory
  set_property(TEST ${testname}.cleanup PROPERTY
    WORKING_DIRECTORY ${PROJECT_SOURCE_DIR}/${dir}
    )
  # register it as the cleanup of a fixture
  set_property(TEST ${testname}.cleanup PROPERTY
    FIXTURES_CLEANUP ${testname}.fixture
    )

  # attach the fixture to the test case
  set_property(TEST ${testname} PROPERTY
    FIXTURES_REQUIRED "${testname}.fixture"
    )

  # all done
endfunction()


# sweep the scratch {products} a python testcase leaves behind, files or folders; the
# {products} come first, for the same reason as above: the testcase command line arguments are
# in ${ARGN}
function(pyre_test_python_cleanup products testfile)
  # generate the name of the testcase that makes the products
  pyre_test_testcase(testname ${testfile} ${ARGN})
  # python testcases run in their source directory, so that's where the products land
  get_filename_component(dir ${testfile} DIRECTORY)

  # register the sweep, running where the testcase ran
  add_test(NAME ${testname}.cleanup
    COMMAND ${BASH_PROGRAM} -c "rm -r ${products}"
    WORKING_DIRECTORY ${PROJECT_SOURCE_DIR}/${dir}
    )
  # the sweep tears down the testcase's fixture
  set_property(TEST ${testname}.cleanup PROPERTY
    FIXTURES_CLEANUP ${testname}.fixture
    )
  # which the testcase advertises, so the sweep runs after it does
  set_property(TEST ${testname} APPEND PROPERTY
    FIXTURES_REQUIRED ${testname}.fixture
    )

  # all done
endfunction()


# sweep the scratch {products} a compiled test driver leaves behind; the arguments past
# {testfile} name the other drivers that share the products, so the sweep can wait for
# the whole pile
function(pyre_test_driver_cleanup products testfile)
  # the sweep and its fixture are named after the first driver in the pile
  pyre_test_testcase(testname ${testfile})

  # register the sweep; drivers run in the build directory, so the sweep does too
  add_test(NAME ${testname}.cleanup
    COMMAND ${BASH_PROGRAM} -c "rm ${products}"
    )
  # the sweep tears down the fixture
  set_property(TEST ${testname}.cleanup PROPERTY
    FIXTURES_CLEANUP ${testname}.fixture
    )
  # every driver that touches the products advertises the fixture, so the sweep runs only
  # after all of them are done
  foreach(driver ${testfile} ${ARGN})
    # generate the name of this consumer
    pyre_test_testcase(drivername ${driver})
    # and attach the fixture
    set_property(TEST ${drivername} APPEND PROPERTY
      FIXTURES_REQUIRED ${testname}.fixture
      )
  endforeach()

  # all done
endfunction()


# register a python script as a test case; use a path relative to {PROJECT_SOURCE_DIR}
function(pyre_test_python_testcase testfile)
  # generate the name of the testcase
  pyre_test_testcase(testname ${testfile} ${ARGN})

  # we run the test cases in their local directory, so we need the base name
  get_filename_component(base ${testfile} NAME)
  # get the relative path to the test case local directory so we can set the working dir
  get_filename_component(dir ${testfile} DIRECTORY)

  # set up the harness
  add_test(NAME ${testname}
    COMMAND ${Python_EXECUTABLE} ./${base} ${ARGN})
  # register the runtime environment requirements
  set_property(TEST ${testname} PROPERTY ENVIRONMENT
    PYTHONPATH=${PYRE_DEST_FULL_PACKAGES}
    # with the bytecode cached in the build tree, out of the source tree
    PYTHONPYCACHEPREFIX=${PROJECT_BINARY_DIR}/pycache
    )
  # launch from the location of the testcase
  set_property(TEST ${testname} PROPERTY
    WORKING_DIRECTORY ${PROJECT_SOURCE_DIR}/${dir}
    )

  # all done
endfunction()


# register a python script as a parallel test case
function(pyre_test_python_testcase_mpi testfile slots)
  # generate the name of the testcase
  pyre_test_testcase(testname ${testfile} ${slots} ${ARGN})

  # we run the test cases in their local directory, so we need the base name
  get_filename_component(base ${testfile} NAME)
  # get the relative path to the test case local directory so we can set the working dir
  get_filename_component(dir ${testfile} DIRECTORY)

  # set up the harness
  add_test(NAME ${testname}
    COMMAND
    ${MPIEXEC} ${MPIEXEC_NUMPROC_FLAG} ${slots} ${PYRE_MPIEXEC_BIND} --hostfile localhost
    ${MPIEXEC_PREFLAGS}
    ${Python_EXECUTABLE} ./${base}
    ${MPIEXEC_POSTFLAGS}
    ${ARGN}
    )
  # register the runtime environment requirements
  set_property(TEST ${testname} PROPERTY ENVIRONMENT
    PYTHONPATH=${PYRE_DEST_FULL_PACKAGES}
    # with the bytecode cached in the build tree, out of the source tree
    PYTHONPYCACHEPREFIX=${PROJECT_BINARY_DIR}/pycache
    )
  # launch from the location of the testcase
  set_property(TEST ${testname} PROPERTY
    WORKING_DIRECTORY ${PROJECT_SOURCE_DIR}/${dir}
    )

  # all done
endfunction()


# register a python script as a test case that requires environment variables to be set up; use
# a path relative to {PROJECT_SOURCE_DIR}
function(pyre_test_python_testcase_env testfile env)
  # generate the name of the testcase
  pyre_test_testcase(testname ${testfile} ${ARGN})

  # we run the test cases in their local directory, so we need the base name
  get_filename_component(base ${testfile} NAME)
  # get the relative path to the test case local directory so we can set the working dir
  get_filename_component(dir ${testfile} DIRECTORY)

  # set up the harness
  add_test(NAME ${testname}
    COMMAND ${BASH_PROGRAM} -c "${Python_EXECUTABLE} ./${base} ${ARGN}"
    )
  # register the runtime environment requirements
  set_property(TEST ${testname} PROPERTY ENVIRONMENT
    ${env}
    PYTHONPATH=${PYRE_DEST_FULL_PACKAGES}
    # with the bytecode cached in the build tree, out of the source tree
    PYTHONPYCACHEPREFIX=${PROJECT_BINARY_DIR}/pycache
    )
  # launch from the location of the testcase
  set_property(TEST ${testname} PROPERTY
    WORKING_DIRECTORY ${PROJECT_SOURCE_DIR}/${dir}
    )

  # all done
endfunction()


# register a python script as a pair of test cases, one for each implementation of journal; use
# a path relative to {PROJECT_SOURCE_DIR}
function(pyre_test_python_testcase_journal testfile)
  # generate the name of the testcase
  pyre_test_testcase(testname ${testfile} ${ARGN})

  # we run the test cases in their local directory, so we need the base name
  get_filename_component(base ${testfile} NAME)
  # get the relative path to the test case local directory so we can set the working dir
  get_filename_component(dir ${testfile} DIRECTORY)

  # go through the implementations
  foreach(flavor libjournal python)
    # the bindings to the c++ library are on unless this is the pure python run
    if(flavor STREQUAL "python")
      # turn them off
      set(switch off)
    else()
      # leave them on
      set(switch on)
    endif()
    # set up the harness
    add_test(NAME ${testname}.${flavor}
      COMMAND ${Python_EXECUTABLE} ./${base} ${ARGN})
    # register the runtime environment requirements
    set_property(TEST ${testname}.${flavor} PROPERTY ENVIRONMENT
      JOURNAL_LIBJOURNAL=${switch}
      PYTHONPATH=${PYRE_DEST_FULL_PACKAGES}
      # with the bytecode cached in the build tree, out of the source tree
      PYTHONPYCACHEPREFIX=${PROJECT_BINARY_DIR}/pycache
      )
    # launch from the location of the testcase
    set_property(TEST ${testname}.${flavor} PROPERTY
      WORKING_DIRECTORY ${PROJECT_SOURCE_DIR}/${dir}
      )
  endforeach()

  # all done
endfunction()

# sweep the scratch {products} a journal testcase leaves behind, once it has run against both
# implementations of the journal; the counterpart of {pyre_test_python_testcase_journal}
function(pyre_test_python_cleanup_journal products testfile)
  # generate the name of the testcase that makes the products
  pyre_test_testcase(testname ${testfile} ${ARGN})
  # python testcases run in their source directory, so that's where the products land
  get_filename_component(dir ${testfile} DIRECTORY)

  # register the sweep, running where the testcase ran
  add_test(NAME ${testname}.cleanup
    COMMAND ${BASH_PROGRAM} -c "rm -r ${products}"
    WORKING_DIRECTORY ${PROJECT_SOURCE_DIR}/${dir}
    )
  # the sweep tears down the testcase's fixture
  set_property(TEST ${testname}.cleanup PROPERTY
    FIXTURES_CLEANUP ${testname}.fixture
    )
  # which the runs against both implementations advertise, so the sweep runs after both
  foreach(flavor libjournal python)
    # this one
    set_property(TEST ${testname}.${flavor} APPEND PROPERTY
      FIXTURES_REQUIRED ${testname}.fixture
      )
  endforeach()

  # all done
endfunction()


# register a python script as a pair of test cases, one for each implementation of journal, that
# also need the environment variables in {env}; use a path relative to {PROJECT_SOURCE_DIR}
function(pyre_test_python_testcase_journal_env testfile env)
  # generate the name of the testcase
  pyre_test_testcase(testname ${testfile} ${ARGN})

  # we run the test cases in their local directory, so we need the base name
  get_filename_component(base ${testfile} NAME)
  # get the relative path to the test case local directory so we can set the working dir
  get_filename_component(dir ${testfile} DIRECTORY)

  # go through the implementations
  foreach(flavor libjournal python)
    # the bindings to the c++ library are on unless this is the pure python run
    if(flavor STREQUAL "python")
      # turn them off
      set(switch off)
    else()
      # leave them on
      set(switch on)
    endif()
    # set up the harness
    add_test(NAME ${testname}.${flavor}
      COMMAND ${Python_EXECUTABLE} ./${base} ${ARGN})
    # register the runtime environment requirements
    set_property(TEST ${testname}.${flavor} PROPERTY ENVIRONMENT
      ${env}
      JOURNAL_LIBJOURNAL=${switch}
      PYTHONPATH=${PYRE_DEST_FULL_PACKAGES}
      # with the bytecode cached in the build tree, out of the source tree
      PYTHONPYCACHEPREFIX=${PROJECT_BINARY_DIR}/pycache
      )
    # launch from the location of the testcase
    set_property(TEST ${testname}.${flavor} PROPERTY
      WORKING_DIRECTORY ${PROJECT_SOURCE_DIR}/${dir}
      )
  endforeach()

  # all done
endfunction()


# register a python script as a test case; use a path relative to {PROJECT_SOURCE_DIR}
function(pyre_test_pyre_driver driver case)
  # generate the name of the testcase
  set(testname "${driver}.${case}")

  # set up the harness
  add_test(NAME ${testname}
    COMMAND ${Python_EXECUTABLE} ${PROJECT_SOURCE_DIR}/bin/${driver} ${ARGN}
    )
  # register the runtime environment requirements
  set_property(TEST ${testname} PROPERTY ENVIRONMENT
    PYTHONPATH=${PYRE_DEST_FULL_PACKAGES}
    # with the bytecode cached in the build tree, out of the source tree
    PYTHONPYCACHEPREFIX=${PROJECT_BINARY_DIR}/pycache
    )

  # all done
endfunction()


# register a test case based on a compiled driver
function(pyre_test_driver testfile)
  # generate the name of the testcase
  pyre_test_testcase(testname ${testfile} ${ARGN})
  # generate the name of the target
  pyre_target(target ${testfile})

  # schedule it to be compiled
  add_executable(${target} ${testfile})
  # with some macros
  target_compile_definitions(${target} PRIVATE PYRE_CORE)
  # that keep their checks in every configuration
  pyre_test_checks(${target})
  # link against my libraries
  target_link_libraries(${target} PUBLIC pyre journal)

  # make it a test case
  add_test(NAME ${testname} COMMAND ${target} ${ARGN})
  # specify the directory for the target compilation products
  pyre_target_directory(${target} tests)

  # all done
endfunction()


# register a test case based on an existing compiled driver
function(pyre_test_driver_case testfile)
  # generate the name of the testcase
  pyre_test_testcase(testname ${testfile} ${ARGN})
  # generate the name of the target
  pyre_target(target ${testfile})

  # make it a test case
  add_test(NAME ${testname} COMMAND ${target} ${ARGN})
  # specify the directory for the target compilation products
  pyre_target_directory(${target} tests)

  # all done
endfunction()


# a test driver with additional environmant variables
function(pyre_test_driver_env testfile env)
  # make the target and the test case
  pyre_test_driver(${testfile} ${ARGN})

  # generate the name of the testcase
  pyre_test_testcase(testname ${testfile} ${ARGN})

  # adjust the environment
  set_property(TEST ${testname}
    APPEND PROPERTY ENVIRONMENT
    ${env}
    )

  # all done
endfunction()


# register a test case with additional environment based on an existing compiled driver
function(pyre_test_driver_env_case testfile env)
  # generate the name of the testcase
  pyre_test_testcase(testname ${testfile} ${env} ${ARGN})
  # generate the name of the target
  pyre_target(target ${testfile})

  # make a test case
  add_test(NAME ${testname} COMMAND ${target} ${ARGN})
  # register the runtime environment requirements
  set_property(TEST ${testname}
    APPEND PROPERTY ENVIRONMENT
    ${env}
    )
  # specify the directory for the target compilation products
  pyre_target_directory(${target} tests)

  # all done
endfunction()


# register a parallel test case based on a compiled driver
function(pyre_test_driver_mpi testfile slots)
  # create the name of the testcase
  pyre_test_testcase(testname ${testfile} ${ARGN})
  # create the name of the target
  pyre_target(target ${testfile})

  # schedule it to be compiled
  add_executable(${target} ${testfile})
  # with some macros
  target_compile_definitions(${target} PRIVATE PYRE_CORE WITH_MPI)
  # that keep their checks in every configuration
  pyre_test_checks(${target})
  # link against my libraries
  target_link_libraries(${target} PUBLIC pyre journal MPI::MPI_CXX)

  # make it a test case
  add_test(NAME ${testname} COMMAND
    ${MPIEXEC} ${MPIEXEC_NUMPROC_FLAG} ${slots} ${PYRE_MPIEXEC_BIND} --hostfile localhost
    ${MPIEXEC_PREFLAGS}
    tests/${target}
    ${MPIEXEC_POSTFLAGS}
    ${ARGN}
    )
  # specify the directory for the target compilation products
  pyre_target_directory(${target} tests)

  # all done
endfunction()


# register a cuda parallel test case based on a compiled driver
function(pyre_test_driver_cuda testfile)
  # create the name of the testcase
  pyre_test_testcase(testname ${testfile} ${ARGN})
  # create the name of the target
  pyre_target(target ${testfile})

  # schedule it to be compiled
  add_executable(${target} ${testfile})
  # with some macros
  target_compile_definitions(${target} PRIVATE PYRE_CORE WITH_CUDA)
  # that keep their checks in every configuration
  pyre_test_checks(${target})
  # link against my libraries
  target_link_libraries(${target} PUBLIC pyre journal cuda)

  # make it a test case
  add_test(NAME ${testname} COMMAND ${target} ${ARGN})
  # specify the directory for the target compilation products
  pyre_target_directory(${target} tests)

  # all done
endfunction()


# end of file
