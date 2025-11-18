# Documentation: black_swaption_engine.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/swaption/black_swaption_engine.pyx`
- **Size:** 3,755 bytes (103 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    """Shifted Lognormal Black-formula swaption engine

    .. warning::
       The engine assumes that the exercise date lies before the
       start date of the passed swap.
    """

**Code Statistics:**
- Classes: 2
- Functions/Methods: 5
- Lines of code: 103

## Source Code

```cython
include '../../types.pxi'
from cython.operator cimport dereference as deref
from quantlib.pricingengines.engine cimport PricingEngine
cimport quantlib.pricingengines._pricing_engine as _pe
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from quantlib.handle cimport shared_ptr, Handle, static_pointer_cast
from quantlib.time.daycounter cimport DayCounter
from quantlib.time.daycounters.simple cimport Actual365Fixed
from quantlib.quote cimport Quote
from quantlib.termstructures.volatility.swaption.swaption_vol_structure \
    cimport SwaptionVolatilityStructure
from ._black_swaption_engine cimport BlackSwaptionEngine as _BlackSwaptionEngine, BachelierSwaptionEngine as _BachelierSwaptionEngine

cpdef enum CashAnnuityModel:
    SwapRate = 0
    DiscountCurve = 1

cdef class BlackSwaptionEngine(PricingEngine):
    """Shifted Lognormal Black-formula swaption engine

    .. warning::
       The engine assumes that the exercise date lies before the
       start date of the passed swap.
    """
    def __init__(self, HandleYieldTermStructure discount_curve not None,
                 vol,
                 DayCounter dc=Actual365Fixed(),
                 Real displacement=0.,
                 CashAnnuityModel model=DiscountCurve,
    ):

        if isinstance(vol, float):
            self._thisptr.reset(
                new _BlackSwaptionEngine(
                    discount_curve.handle,
                    <Volatility>vol,
                    deref(dc._thisptr),
                    displacement,
                    <_BlackSwaptionEngine.CashAnnuityModel>model,
                )
            )
        elif isinstance(vol, Quote):
            self._thisptr.reset(
                new _BlackSwaptionEngine(
                    discount_curve.handle,
                    (<Quote>vol).handle(),
                    deref(dc._thisptr),
                    displacement,
                    <_BlackSwaptionEngine.CashAnnuityModel>model,
                )
            )
        else:
            self._thisptr.reset(
                new _BlackSwaptionEngine(
                    discount_curve.handle,
                    SwaptionVolatilityStructure.swaption_vol_handle(vol),
                    <_BlackSwaptionEngine.CashAnnuityModel>model,
                )
            )


cdef class BachelierSwaptionEngine(PricingEngine):
    """Normal Bachelier-formula swaption engine

    .. warning::
       The engine assumes that the exercise date lies before the
       start date of the passed swap.
    """
    def __init__(
            self,
            HandleYieldTermStructure discount_curve not None,
            vol,
            DayCounter dc=Actual365Fixed(),
            CashAnnuityModel model=DiscountCurve,
    ):

        if isinstance(vol, float):
            self._thisptr.reset(
                new _BachelierSwaptionEngine(
                    discount_curve.handle,
                    <Volatility>vol,
                    deref(dc._thisptr),
                    <_BachelierSwaptionEngine.CashAnnuityModel>model,
                )
            )
        elif isinstance(vol, Quote):
            self._thisptr.reset(
                new _BachelierSwaptionEngine(
                    discount_curve.handle,
                    (<Quote>vol).handle(),
                    deref(dc._thisptr),
                    <_BachelierSwaptionEngine.CashAnnuityModel>model,
                )
            )
        else:
            self._thisptr.reset(
                new _BachelierSwaptionEngine(
                    discount_curve.handle,
                    SwaptionVolatilityStructure.swaption_vol_handle(vol),
                    <_BachelierSwaptionEngine.CashAnnuityModel>model,
                )
            )

```

## Detailed Analysis

### Classes Defined

- `BlackSwaptionEngine`
- `BachelierSwaptionEngine`

### Functions/Methods

- `__init__()`
- `__init__()`

## Keywords Extracted

5 keywords identified (see `black_swaption_engine.pyx_kw.md`)

## Related Files

**Imported modules:**

- `._black_swaption_engine`
- `Actual365Fixed`
- `BlackSwaptionEngine`
- `DayCounter`
- `HandleYieldTermStructure`
- `PricingEngine`
- `Quote`
- `SwaptionVolatilityStructure`
- `cython.operator`
- `dereference`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.pricingengines.engine`
- `quantlib.quote`
- `quantlib.termstructures.volatility.swaption.swaption_vol_structure`

---
*Generated: 2025-11-18 08:04:21*
