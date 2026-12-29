# Claim Index

Upstream pin: 0085a1ff885d6a446369cf73a4430f75af22be55
Format: claim | citation | exact source substring checked by verify_upstream.py | harness case

- C01 | src/xrpld/app/misc/detail/AmendmentTable.cpp:1-1000 | `AmendmentTable` | amendment_table
- C02 | src/xrpld/app/misc/AmendmentTable.h:1-1000 | `AmendmentTable` | amendment_header
- C03 | src/libxrpl/protocol/ErrorCodes.cpp:1-200 | `amendmentBlocked` | amendment_blocked
- C04 | src/libxrpl/protocol/ErrorCodes.cpp:1-200 | `Amendment` | ledger_amendment
- C05 | src/xrpld/app/misc/detail/AmendmentTable.cpp:1-1000 | `Amendment` | amendment_impl
- C06 | src/xrpld/app/misc/AmendmentTable.h:1-1000 | `Amendment` | amendment_support

Artifacts: REPORT.md, INDEX.md, harness.py, verify_upstream.py, logs/harness.log, logs/verify.log, logs/clean-rerun.log, logs/tamper.log, MANIFEST.sha256, .github/workflows/evidence.yml, .github/workflows/tamper.yml.
