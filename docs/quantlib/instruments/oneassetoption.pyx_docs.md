# Documentation: oneassetoption.pyx

## File Metadata

- **Path:** `quantlib/instruments/oneassetoption.pyx`
- **Size:** 1,139 bytes (50 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

Option on a single asset

**Code Statistics:**
- Classes: 2
- Functions/Methods: 13
- Lines of code: 50

## Source Code

```cython
"""Option on a single asset"""
cdef class OneAssetOption(Option):
    """Base class for option on a single asset"""
    cdef inline _oa.OneAssetOption* as_ptr(self) noexcept nogil:
        return <_oa.OneAssetOption*>self._thisptr.get()

    @property
    def delta(self):
        return self.as_ptr().delta()

    @property
    def delta_forward(self):
        return self.as_ptr().deltaForward()

    @property
    def elasticity(self):
        return self.as_ptr().elasticity()

    @property
    def gamma(self):
        return self.as_ptr().gamma()

    @property
    def theta(self):
        return self.as_ptr().theta()

    @property
    def theta_per_day(self):
        return self.as_ptr().thetaPerDay()

    @property
    def vega(self):
        return self.as_ptr().vega()

    @property
    def rho(self):
        return self.as_ptr().rho()

    @property
    def dividend_rho(self):
        return self.as_ptr().dividendRho()

    @property
    def strike_sensitivity(self):
        return self.as_ptr().strikeSensitivity()

    @property
    def itm_cash_probability(self):
        return self.as_ptr().itmCashProbability()

```

## Detailed Analysis

### Classes Defined

- `OneAssetOption`

### Functions/Methods

- `delta()`
- `delta_forward()`
- `elasticity()`
- `gamma()`
- `theta()`
- `theta_per_day()`
- `vega()`
- `rho()`
- `dividend_rho()`
- `strike_sensitivity()`
- `itm_cash_probability()`

## Keywords Extracted

15 keywords identified (see `oneassetoption.pyx_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
