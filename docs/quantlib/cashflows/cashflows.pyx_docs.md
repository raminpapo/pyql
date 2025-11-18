# Documentation: cashflows.pyx

## File Metadata

- **Path:** `quantlib/cashflows/cashflows.pyx`
- **Size:** 1,905 bytes (38 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 5
- Lines of code: 38

## Source Code

```cython
from cython.operator cimport dereference as deref
from libcpp cimport bool
from quantlib.termstructures.yield_term_structure cimport YieldTermStructure
from quantlib.time.date cimport Date
from ..cashflow cimport Leg
from ._cashflows cimport CashFlows

def previous_cash_flow_amount(Leg leg, bool include_settlement_date_flows, Date settlement_date=Date()):
    return CashFlows.previousCashFlowAmount(leg._thisptr, include_settlement_date_flows, settlement_date._thisptr)

def next_cash_flow_amount(Leg leg, bool include_settlement_date_flows, Date settlement_date=Date()):
    return CashFlows.nextCashFlowAmount(leg._thisptr, include_settlement_date_flows, settlement_date._thisptr)


def npv(Leg leg, YieldTermStructure discount_curve, bool include_settlement_date_flows,
        Date settlement_date=Date(), Date npv_date=Date()):
    return CashFlows.npv(leg._thisptr,
                         deref(discount_curve.as_yts_ptr()),
                         include_settlement_date_flows,
                         settlement_date._thisptr,
                         npv_date._thisptr)

def bps(Leg leg, YieldTermStructure discount_curve, bool include_settlement_date_flows,
        Date settlement_date=Date(), Date npv_date=Date()):
    return CashFlows.bps(leg._thisptr,
                         deref(discount_curve.as_yts_ptr()),
                         include_settlement_date_flows,
                         settlement_date._thisptr,
                         npv_date._thisptr)

def npvbps(Leg leg, YieldTermStructure discount_curve, bool include_settlement_date_flows,
        Date settlement_date=Date(), Date npv_date=Date()):
    return CashFlows.npvbps(leg._thisptr,
                            deref(discount_curve.as_yts_ptr()),
                            include_settlement_date_flows,
                            settlement_date._thisptr,
                            npv_date._thisptr)

```

## Detailed Analysis


### Functions/Methods

- `previous_cash_flow_amount()`
- `next_cash_flow_amount()`
- `npv()`
- `bps()`
- `npvbps()`

## Keywords Extracted

5 keywords identified (see `cashflows.pyx_kw.md`)

## Related Files

**Imported modules:**

- `..cashflow`
- `._cashflows`
- `CashFlows`
- `Date`
- `Leg`
- `YieldTermStructure`
- `bool`
- `cython.operator`
- `dereference`
- `libcpp`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.time.date`

---
*Generated: 2025-11-18 08:04:21*
