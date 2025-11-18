# Documentation: _inflation_coupon_pricer.pxd

## File Metadata

- **Path:** `quantlib/cashflows/_inflation_coupon_pricer.pxd`
- **Size:** 584 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 14

## Source Code

```cython
from quantlib.handle cimport shared_ptr, Handle
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib._cashflow cimport Leg
cdef extern from 'ql/cashflows/inflationcouponpricer.hpp' namespace 'QuantLib':
    cdef cppclass InflationCouponPricer:
        pass

    void setCouponPricer(const Leg& leg,
                         const shared_ptr[InflationCouponPricer]&)

    cdef cppclass YoYInflationCouponPricer(InflationCouponPricer):
        YoYInflationCouponPricer(
            const Handle[YieldTermStructure]& nominalTermStructure) except +

```

## Detailed Analysis

### Classes Defined

- `InflationCouponPricer`
- `YoYInflationCouponPricer`

## Keywords Extracted

4 keywords identified (see `_inflation_coupon_pricer.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Leg`
- `YieldTermStructure`
- `quantlib._cashflow`
- `quantlib.handle`
- `quantlib.termstructures._yield_term_structure`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
