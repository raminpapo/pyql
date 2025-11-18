# Documentation: lognormal_cmsspread_pricer.pyx

## File Metadata

- **Path:** `quantlib/experimental/coupons/lognormal_cmsspread_pricer.pyx`
- **Size:** 1,541 bytes (37 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 37

## Source Code

```cython
include '../../types.pxi'

from quantlib.handle cimport Handle, optional, shared_ptr, static_pointer_cast

from .cms_spread_coupon cimport CmsSpreadCouponPricer
from quantlib.cashflows.coupon_pricer cimport CmsCouponPricer
from quantlib.quote cimport Quote
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from quantlib.termstructures.volatility.volatilitytype cimport VolatilityType
from quantlib.utilities.null cimport Null
cimport quantlib.cashflows._coupon_pricer as _cp
from . cimport _lognormal_cmsspread_pricer as _lcp

cdef class LognormalCmsSpreadPricer(CmsSpreadCouponPricer):
    def __init__(self, CmsCouponPricer cms_pricer not None,
                 Quote correlation not None,
                 HandleYieldTermStructure coupon_discount_curve=HandleYieldTermStructure(),
                 Size integration_points=16,
                 vol_type=None,
                 Real shift1=Null[Real](),
                 Real shift2=Null[Real]()):
        cdef optional[VolatilityType] vol_type_option
        if vol_type is not None:
            vol_type_option = <VolatilityType>vol_type

        self._thisptr = shared_ptr[_cp.FloatingRateCouponPricer](
            new _lcp.LognormalCmsSpreadPricer(
                static_pointer_cast[_cp.CmsCouponPricer](cms_pricer._thisptr),
                correlation.handle(),
                coupon_discount_curve.handle,
                integration_points,
                vol_type_option,
                shift1,
                shift2
            )
        )

```

## Detailed Analysis

### Classes Defined

- `LognormalCmsSpreadPricer`

### Functions/Methods

- `__init__()`

## Keywords Extracted

4 keywords identified (see `lognormal_cmsspread_pricer.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.cms_spread_coupon`
- `CmsCouponPricer`
- `CmsSpreadCouponPricer`
- `Handle`
- `HandleYieldTermStructure`
- `Null`
- `Quote`
- `VolatilityType`
- `_lognormal_cmsspread_pricer`
- `quantlib.cashflows._coupon_pricer`
- `quantlib.cashflows.coupon_pricer`
- `quantlib.handle`
- `quantlib.quote`
- `quantlib.termstructures.volatility.volatilitytype`

---
*Generated: 2025-11-18 08:04:21*
