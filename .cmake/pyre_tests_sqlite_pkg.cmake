# -*- cmake -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


#
# sqlite capability tests
#
pyre_test_python_testcase(tests/sqlite.pkg/sanity.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_database.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_attach.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_table.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_references.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_where_like_escape.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_defaults.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_values.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_where_date.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_update_nothing.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_transaction.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_insert_defaults.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_cast.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_projection_derived.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_null_text.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_null_disjunction.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_null_conjunction.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_null_projection.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_comparison_projection.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_logical_projection.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_aggregate_count.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_aggregate_types.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_types.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_decimal_scale.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_decimal_rounding.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_rollback.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_table_exist_ok.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_table_missing_ok.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_index.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_change_column_added.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_change_column_renamed.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_change_column_dropped.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_change_unique.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_describe_columns.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_describe_constraints.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_describe_indexes.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_describe_missing.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_migrations_stamp.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_migrations_unrecorded.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_migrations_ahead.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_migrations_migrate.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_migrations_failed.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_scratch.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_migrations_differences.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_migrations_same.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_migrations_adopt.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_migrations_adopt_refused.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_migrations_adopt_recorded.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_migrations_draft.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_identity.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_isin.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_paging.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_join.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_isin_query.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_isin_query_correlated.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_returning_insert.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_returning_foreign.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_upsert_replace.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_upsert_keep.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_upsert_generated.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_floor.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_nested_rollback.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_update_atomic.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_lock_refused.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_reserved_names.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_parameters.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_error_constraint.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_error_check.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_error_syntax.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_error_missing.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_error_busy.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_error_module.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_error_detached.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_load.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_load_defaults.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_csv_absent.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_csv_absent_refused.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_load_null.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_load_atomic.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_prepare_select.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_prepare_update.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_prepare_delete.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_prepare_paging.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_prepare_returning.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_prepare_constant.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_select_slot.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_select_nested.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_prepare_nested.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_select_interrupted.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_select_batches.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_reproduce.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_reproduce_forward.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_reproduce_dangling.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_prepare_many.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_prepare_many_failed.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_prepare_many_block.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_foreign_dangling.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_reference_table.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_foreign_cascade.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_foreign_restrict.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_foreign_composite.py)
pyre_test_python_testcase(tests/sqlite.pkg/sqlite_foreign_action.py)

# {sqlite_error_busy} keeps the database it locks
set(sqlite_error_busy_cleanup
  "rm -f sqlite_error_busy.sql"
  )
pyre_test_testcase_shell_fixture(
  "" "${sqlite_error_busy_cleanup}"
  tests/sqlite.pkg/sqlite_error_busy.py
  )

# cleanup
add_test(NAME tests.sqlite.clean
  WORKING_DIRECTORY "${PROJECT_SOURCE_DIR}/tests/sqlite.pkg"
  COMMAND ${BASH_PROGRAM} -c "rm pyre.sql")

# make the fixture
set_property(TEST tests.sqlite.pkg.sqlite_attach.py PROPERTY
  FIXTURES_SETUP SQLITE)
set_property(TEST tests.sqlite.clean PROPERTY
  FIXTURES_CLEANUP SQLITE)

# set up the dependencies
set_property(TEST tests.sqlite.pkg.sqlite_table.py PROPERTY
  FIXTURES_REQUIRED SQLITE)

set_property(TEST tests.sqlite.pkg.sqlite_references.py PROPERTY
  FIXTURES_REQUIRED SQLITE)


# end of file
