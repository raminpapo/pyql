# Documentation: fdblackscholesvanillaengine.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/fdblackscholesvanillaengine.pyx`
- **Size:** 2,177 bytes (53 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 53

## Source Code

```cython
from libcpp cimport bool

from cython.operator cimport dereference as deref
from quantlib.utilities.null cimport Null
from quantlib.instruments.dividendschedule cimport DividendSchedule
from quantlib.handle cimport static_pointer_cast, shared_ptr
from quantlib.types cimport Size, Real
from quantlib.pricingengines._pricing_engine cimport PricingEngine as QlPricingEngine
from quantlib.processes.black_scholes_process cimport GeneralizedBlackScholesProcess
from quantlib.methods.finitedifferences.solvers.fdmbackwardsolver cimport FdmSchemeDesc

cimport quantlib.processes._black_scholes_process as _bsp

cdef class FdBlackScholesVanillaEngine(PricingEngine):
    def __init__(self, GeneralizedBlackScholesProcess process,
                 Size t_grid=100,
                 Size x_grid=100,
                 Size damping_steps=0,
                 FdmSchemeDesc scheme=FdmSchemeDesc.Douglas(),
                 bool local_vol=False,
                 Real illegal_local_vol_overwrite=-Null[Real](),
                 CashDividendModel cash_dividend_model=Spot,
                 DividendSchedule dividends=None):
        cdef shared_ptr[_bsp.GeneralizedBlackScholesProcess] process_ptr = \
            static_pointer_cast[_bsp.GeneralizedBlackScholesProcess](process._thisptr)
        if dividends is not None:
            self._thisptr.reset(
                new _fdbs.FdBlackScholesVanillaEngine(
                    process_ptr,
                    dividends.schedule,
                    t_grid,
                    x_grid,
                    damping_steps,
                    deref(scheme._thisptr),
                    local_vol,
                    illegal_local_vol_overwrite,
                    cash_dividend_model
                )
            )
        else:
            self._thisptr.reset(
                new _fdbs.FdBlackScholesVanillaEngine(
                    process_ptr,
                    t_grid,
                    x_grid,
                    damping_steps,
                    deref(scheme._thisptr),
                    local_vol,
                    illegal_local_vol_overwrite,
                    cash_dividend_model
                )
            )

```

## Detailed Analysis

### Classes Defined

- `FdBlackScholesVanillaEngine`

### Functions/Methods

- `__init__()`

## Keywords Extracted

4 keywords identified (see `fdblackscholesvanillaengine.pyx_kw.md`)

## Related Files

**Imported modules:**

- `DividendSchedule`
- `FdmSchemeDesc`
- `GeneralizedBlackScholesProcess`
- `Null`
- `PricingEngine`
- `Size`
- `bool`
- `cython.operator`
- `dereference`
- `libcpp`
- `quantlib.handle`
- `quantlib.instruments.dividendschedule`
- `quantlib.methods.finitedifferences.solvers.fdmbackwardsolver`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.processes._black_scholes_process`

---
*Generated: 2025-11-18 08:04:21*
