# Documentation: cms_spread_coupon.pxd

## File Metadata

- **Path:** `quantlib/experimental/coupons/cms_spread_coupon.pxd`
- **Size:** 414 bytes (13 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 3
- Lines of code: 13

## Source Code

```cython
from quantlib.cashflows.floating_rate_coupon cimport FloatingRateCoupon
from quantlib.cashflows.coupon_pricer cimport FloatingRateCouponPricer
from quantlib.cashflows.cap_floored_coupon cimport CappedFlooredCoupon

cdef class CmsSpreadCoupon(FloatingRateCoupon):
    pass

cdef class CappedFlooredCmsSpreadCoupon(CappedFlooredCoupon):
    pass

cdef class CmsSpreadCouponPricer(FloatingRateCouponPricer):
    pass

```

## Detailed Analysis

### Classes Defined

- `CmsSpreadCoupon`
- `CappedFlooredCmsSpreadCoupon`
- `CmsSpreadCouponPricer`

## Keywords Extracted

4 keywords identified (see `cms_spread_coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `CappedFlooredCoupon`
- `FloatingRateCoupon`
- `FloatingRateCouponPricer`
- `quantlib.cashflows.cap_floored_coupon`
- `quantlib.cashflows.coupon_pricer`
- `quantlib.cashflows.floating_rate_coupon`

---
*Generated: 2025-11-18 08:04:21*
