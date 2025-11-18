# Documentation: make_swaption.pyx

## File Metadata

- **Path:** `quantlib/instruments/make_swaption.pyx`
- **Size:** 2,842 bytes (72 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 13
- Lines of code: 72

## Source Code

```cython
from cython.operator cimport dereference as deref
from quantlib.utilities.null cimport Null
from quantlib.instruments.swap cimport Swap
from quantlib.handle cimport static_pointer_cast, shared_ptr
from quantlib.indexes.swap_index cimport SwapIndex
from quantlib.time.date cimport Period, Date
from quantlib.time.businessdayconvention cimport BusinessDayConvention
from quantlib.time._period cimport Days
cimport quantlib.indexes._swap_index as _si
cimport quantlib._instrument as _in
from quantlib.pricingengines.engine cimport PricingEngine
from quantlib.instruments._swaption cimport Swaption as _Swaption, Type, Method
from quantlib.instruments.swaption cimport Swaption
from quantlib.instruments._vanillaswap cimport VanillaSwap
from quantlib.instruments.swap cimport Type as SwapType

cdef class MakeSwaption:
    def __init__(self, SwapIndex swap_index,
                 option_tenor,
                 Rate strike=Null[Real]()):
        if isinstance(option_tenor, Date):
            self._thisptr = new _make_swaption.MakeSwaption(
                static_pointer_cast[_si.SwapIndex](swap_index._thisptr),
                (<Date>option_tenor)._thisptr,
                strike)
        elif isinstance(option_tenor, Period):
            self._thisptr = new _make_swaption.MakeSwaption(
                static_pointer_cast[_si.SwapIndex](swap_index._thisptr),
                deref((<Period>option_tenor)._thisptr),
                strike)
        else:
            raise TypeError("'option_tenor' type needs to be either Date or Period")

    def __dealloc__(self):
        if self._thisptr is not NULL:
            del self._thisptr
            self._thisptr = NULL

    def __call__(self):
        cdef Swaption instance = Swaption.__new__(Swaption)
        cdef shared_ptr[_Swaption] temp = _make_swaption.get(deref(self._thisptr))
        instance._thisptr = static_pointer_cast[_in.Instrument](temp)
        return instance

    def with_settlement_type(self, Type delivery):
        self._thisptr.withSettlementType(delivery)
        return self

    def with_settlement_method(self, Method method):
        self._thisptr.withSettlementMethod(method)
        return self

    def with_option_convention(self, BusinessDayConvention bdc):
        self._thisptr.withOptionConvention(bdc)
        return self

    def with_exercise_date(self, Date exercise_date not None):
        self._thisptr.withExerciseDate(exercise_date._thisptr)
        return self

    def with_underlying_type(self, SwapType swap_type):
        self._thisptr.withUnderlyingType(swap_type)
        return self

    def with_nominal(self, Real nominal):
        self._thisptr.withNominal(nominal)
        return self

    def with_pricing_engine(self, PricingEngine engine not None):
        self._thisptr.withPricingEngine(engine._thisptr)
        return self

```

## Detailed Analysis

### Classes Defined

- `MakeSwaption`

### Functions/Methods

- `__init__()`
- `__dealloc__()`
- `__call__()`
- `with_settlement_type()`
- `with_settlement_method()`
- `with_option_convention()`
- `with_exercise_date()`
- `with_underlying_type()`
- `with_nominal()`
- `with_pricing_engine()`

## Keywords Extracted

14 keywords identified (see `make_swaption.pyx_kw.md`)

## Related Files

**Imported modules:**

- `BusinessDayConvention`
- `Days`
- `Null`
- `Period`
- `PricingEngine`
- `Swap`
- `SwapIndex`
- `Swaption`
- `Type`
- `VanillaSwap`
- `cython.operator`
- `dereference`
- `quantlib._instrument`
- `quantlib.handle`
- `quantlib.indexes._swap_index`

---
*Generated: 2025-11-18 08:04:21*
