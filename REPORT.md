# Postfiatd Amendment Activation Evidence Pack

Upstream: postfiatorg/postfiatd
Pinned commit: 0085a1ff885d6a446369cf73a4430f75af22be55
Scope: amendment voting thresholds, activation, blocked state, synthetic model. No Discord.

## Method and limits

harness.py is a deterministic stdlib-only synthetic voting model (80% threshold over flag ledgers, activation delay, blocked on unknown amendment), not postfiatd execution. Claims map in INDEX.md to citations, exact substrings checked at the pin, and harness cases. Tamper workflow expected to fail.

## Claims

- C01: AmendmentTable tracks amendment state for activation. Citation src/xrpld/app/misc/detail/AmendmentTable.cpp:1-1000; harness case amendment_table.
- C02: AmendmentTable header declares the amendment registry interface. Citation src/xrpld/app/misc/AmendmentTable.h:1-1000; harness case amendment_header.
- C03: RPC amendmentBlocked error signals unsupported amendment activation. Citation src/libxrpl/protocol/ErrorCodes.cpp:1-200; harness case amendment_blocked.
- C04: Error code table contains amendment-blocked entry. Citation src/libxrpl/protocol/ErrorCodes.cpp:1-200; harness case ledger_amendment.
- C05: AmendmentTable implementation contains amendment identifiers. Citation src/xrpld/app/misc/detail/AmendmentTable.cpp:1-1000; harness case amendment_impl.
- C06: Header references amendment support concepts. Citation src/xrpld/app/misc/AmendmentTable.h:1-1000; harness case amendment_support.

## Reproduce

python3 harness.py
python3 verify_upstream.py
sha256sum -c MANIFEST.sha256
