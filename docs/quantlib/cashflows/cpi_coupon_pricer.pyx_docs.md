# Documentation: cpi_coupon_pricer.pyx

## File Metadata

- **Path:** `quantlib/cashflows/cpi_coupon_pricer.pyx`
- **Size:** 451 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 10

## Source Code

```cython
from quantlib.handle cimport shared_ptr
from ._inflation_coupon_pricer cimport InflationCouponPricer as QlInflationCouponPricer
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure

cdef class CPICouponPricer(InflationCouponPricer):
    def __init__(self, HandleYieldTermStructure nominal_ts):
        self._thisptr = shared_ptr[QlInflationCouponPricer](
            new _cpi.CPICouponPricer(nominal_ts.handle)
        )

```

## Detailed Analysis

### Classes Defined

- `CPICouponPricer`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `cpi_coupon_pricer.pyx_kw.md`)

## Related Files

**Imported modules:**

- `._inflation_coupon_pricer`
- `HandleYieldTermStructure`
- `InflationCouponPricer`
- `quantlib.handle`
- `quantlib.termstructures.yield_term_structure`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
