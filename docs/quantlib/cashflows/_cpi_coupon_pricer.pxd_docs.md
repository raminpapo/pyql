# Documentation: _cpi_coupon_pricer.pxd

## File Metadata

- **Path:** `quantlib/cashflows/_cpi_coupon_pricer.pxd`
- **Size:** 409 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
from quantlib.handle cimport Handle
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from ._inflation_coupon_pricer cimport InflationCouponPricer
cdef extern from 'ql/cashflows/cpicouponpricer.hpp' namespace 'QuantLib':
    cdef cppclass CPICouponPricer(InflationCouponPricer):
        CPICouponPricer(
            const Handle[YieldTermStructure]& nominalTermStructure) except +

```

## Detailed Analysis

### Classes Defined

- `CPICouponPricer`

## Keywords Extracted

3 keywords identified (see `_cpi_coupon_pricer.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._inflation_coupon_pricer`
- `Handle`
- `InflationCouponPricer`
- `YieldTermStructure`
- `quantlib.handle`
- `quantlib.termstructures._yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
