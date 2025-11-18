# Documentation: _lognormal_cmsspread_pricer.pxd

## File Metadata

- **Path:** `quantlib/experimental/coupons/_lognormal_cmsspread_pricer.pxd`
- **Size:** 1,038 bytes (20 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 20

## Source Code

```cython
include '../../types.pxi'
from libcpp.string cimport string
from quantlib.handle cimport shared_ptr, Handle, optional
from ._cms_spread_coupon cimport CmsSpreadCouponPricer
from quantlib.cashflows._coupon_pricer cimport CmsCouponPricer
from quantlib._quote cimport Quote
from quantlib.termstructures.volatility.volatilitytype cimport VolatilityType
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure

cdef extern from 'ql/experimental/coupons/lognormalcmsspreadpricer.hpp' namespace 'QuantLib':
    cdef cppclass LognormalCmsSpreadPricer(CmsSpreadCouponPricer):
        LognormalCmsSpreadPricer(
            const shared_ptr[CmsCouponPricer] cmsPricer,
            const Handle[Quote] &correlation,
            const Handle[YieldTermStructure] &couponDiscountCurve, # = Handle[YieldTermStructure]()
            const Size IntegrationPoints, # = 16,
            optional[VolatilityType] volatilityType, # = boost::none,
            const Real shift1, # = Null<Real>
            const Real shift2) # = Null<Real>

```

## Detailed Analysis

### Classes Defined

- `LognormalCmsSpreadPricer`

## Keywords Extracted

3 keywords identified (see `_lognormal_cmsspread_pricer.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._cms_spread_coupon`
- `CmsCouponPricer`
- `CmsSpreadCouponPricer`
- `Quote`
- `VolatilityType`
- `YieldTermStructure`
- `libcpp.string`
- `quantlib._quote`
- `quantlib.cashflows._coupon_pricer`
- `quantlib.handle`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.termstructures.volatility.volatilitytype`
- `shared_ptr`
- `string`

---
*Generated: 2025-11-18 08:04:21*
