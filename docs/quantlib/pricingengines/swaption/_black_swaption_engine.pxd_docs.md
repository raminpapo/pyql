# Documentation: _black_swaption_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/swaption/_black_swaption_engine.pxd`
- **Size:** 2,912 bytes (52 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 8
- Lines of code: 52

## Source Code

```cython
include '../../types.pxi'
from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.handle cimport Handle
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib.termstructures.volatility.swaption._swaption_vol_structure \
    cimport SwaptionVolatilityStructure
from quantlib.time._daycounter cimport DayCounter
from quantlib._quote cimport Quote

cdef extern from 'ql/pricingengines/swaption/blackswaptionengine.hpp' namespace 'QuantLib::detail':
    cdef cppclass BlackStyleSwaptionEngine[T](PricingEngine):
        BlackStyleSwaptionEngine()
        enum CashAnnuityModel:
            SwapRate
            DiscountCurve
    cdef struct Black76Spec:
        pass

    cdef struct BachelierSpec:
        pass

#ctypedef BlackSwaptionEngine.CashAnnuityModel CashAnnuityModel

cdef extern from 'ql/pricingengines/swaption/blackswaptionengine.hpp' namespace 'QuantLib':
    cdef cppclass BlackSwaptionEngine(BlackStyleSwaptionEngine[Black76Spec]):
        BlackSwaptionEngine(const Handle[YieldTermStructure]& discountCurve,
                            Volatility vol,
                            const DayCounter& dc, #=Actual365Fixed(),
                            Real displacement, #= 0.0,
                            BlackSwaptionEngine.CashAnnuityModel model)# = DiscountCurve);
        BlackSwaptionEngine(const Handle[YieldTermStructure]& discountCurve,
                            const Handle[Quote]& vol,
                            const DayCounter& dc,# = Actual365Fixed(),
                            Real displacement, #= 0.0,
                            BlackSwaptionEngine.CashAnnuityModel model)# = DiscountCurve);
        BlackSwaptionEngine(const Handle[YieldTermStructure]& discountCurve,
                            const Handle[SwaptionVolatilityStructure]& vol,
                            BlackSwaptionEngine.CashAnnuityModel model) except +# = DiscountCurve)

    cdef cppclass BachelierSwaptionEngine(BlackStyleSwaptionEngine[BachelierSpec]):
        BachelierSwaptionEngine(const Handle[YieldTermStructure]& discountCurve,
                                Volatility vol,
                                const DayCounter& dc,# = Actual365Fixed(),
                                BachelierSwaptionEngine.CashAnnuityModel model)# = DiscountCurve);
        BachelierSwaptionEngine(const Handle[YieldTermStructure]& discountCurve,
                                const Handle[Quote]& vol,
                                const DayCounter& dc,# = Actual365Fixed(),
                                BachelierSwaptionEngine.CashAnnuityModel model)# = DiscountCurve);
        BachelierSwaptionEngine(const Handle[YieldTermStructure]& discountCurve,
                                const Handle[SwaptionVolatilityStructure]& vol,
                                BachelierSwaptionEngine.CashAnnuityModel model) except +# = DiscountCurve)

```

## Detailed Analysis

### Classes Defined

- `BlackSwaptionEngine`
- `BachelierSwaptionEngine`

## Keywords Extracted

8 keywords identified (see `_black_swaption_engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `DayCounter`
- `Handle`
- `PricingEngine`
- `Quote`
- `SwaptionVolatilityStructure`
- `YieldTermStructure`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.termstructures.volatility.swaption._swaption_vol_structure`
- `quantlib.time._daycounter`

---
*Generated: 2025-11-18 08:04:21*
