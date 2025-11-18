# Documentation: inflation_coupon_pricer.pyx

## File Metadata

- **Path:** `quantlib/cashflows/inflation_coupon_pricer.pyx`
- **Size:** 707 bytes (20 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    """ Parameters
        ----------
        leg : Leg object
        pricer : InflationCouponPricer"""

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 20

## Source Code

```cython
from quantlib.cashflow cimport Leg
from .inflation_coupon_pricer cimport InflationCouponPricer
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure

cdef class InflationCouponPricer:
    pass

cdef class YoYInflationCouponPricer(InflationCouponPricer):
    def __init__(self, HandleYieldTermStructure nominal_ts):
        self._thisptr = shared_ptr[_icp.InflationCouponPricer](
            new _icp.YoYInflationCouponPricer(nominal_ts.handle)
        )

def set_coupon_pricer(Leg leg, InflationCouponPricer pricer):
    """ Parameters
        ----------
        leg : Leg object
        pricer : InflationCouponPricer"""
    _icp.setCouponPricer(leg._thisptr, pricer._thisptr)

```

## Detailed Analysis

### Classes Defined

- `InflationCouponPricer`
- `YoYInflationCouponPricer`

### Functions/Methods

- `__init__()`
- `set_coupon_pricer()`

## Keywords Extracted

5 keywords identified (see `inflation_coupon_pricer.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.inflation_coupon_pricer`
- `HandleYieldTermStructure`
- `InflationCouponPricer`
- `Leg`
- `quantlib.cashflow`
- `quantlib.termstructures.yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
