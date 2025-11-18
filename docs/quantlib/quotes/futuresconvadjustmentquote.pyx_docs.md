# Documentation: futuresconvadjustmentquote.pyx

## File Metadata

- **Path:** `quantlib/quotes/futuresconvadjustmentquote.pyx`
- **Size:** 1,864 bytes (52 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 7
- Lines of code: 52

## Source Code

```cython
from libcpp.string cimport string
from cython.operator cimport dereference as deref
from quantlib.handle cimport static_pointer_cast
from quantlib.time.date cimport Date, _pydate_from_qldate
from quantlib.indexes.ibor_index cimport IborIndex
cimport quantlib.indexes._ibor_index as _ii

cdef class FuturesConvAdjustmentQuote(Quote):
    def __init__(self, IborIndex index, futures_date_or_code,
                 Quote futures_quote,
                 Quote volatility,
                 Quote mean_reversion):
        if isinstance(futures_date_or_code, Date):
            self._thisptr.reset(
                new _fcaq.FuturesConvAdjustmentQuote(
                    static_pointer_cast[_ii.IborIndex](index._thisptr),
                    (<Date>futures_date_or_code)._thisptr,
                    futures_quote.handle(),
                    volatility.handle(),
                    mean_reversion.handle()
                )
            )
        elif isinstance(futures_date_or_code, str):
            self._thisptr.reset(
                new _fcaq.FuturesConvAdjustmentQuote(
                    static_pointer_cast[_ii.IborIndex](index._thisptr),
                    <string>futures_date_or_code.encode(),
                    futures_quote.handle(),
                    volatility.handle(),
                    mean_reversion.handle()
                )
            )

    cdef inline _fcaq.FuturesConvAdjustmentQuote* as_ptr(self):
        return <_fcaq.FuturesConvAdjustmentQuote*>self._thisptr.get()

    @property
    def futures_value(self):
        return self.as_ptr().futuresValue()

    @property
    def volatility(self):
        return self.as_ptr().volatility()

    @property
    def mean_reversion(self):
        return self.as_ptr().meanReversion()

    @property
    def imm_date(self):
        return _pydate_from_qldate(self.as_ptr().immDate())

```

## Detailed Analysis

### Classes Defined

- `FuturesConvAdjustmentQuote`

### Functions/Methods

- `__init__()`
- `futures_value()`
- `volatility()`
- `mean_reversion()`
- `imm_date()`

## Keywords Extracted

8 keywords identified (see `futuresconvadjustmentquote.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `IborIndex`
- `cython.operator`
- `dereference`
- `libcpp.string`
- `quantlib.handle`
- `quantlib.indexes._ibor_index`
- `quantlib.indexes.ibor_index`
- `quantlib.time.date`
- `static_pointer_cast`
- `string`

---
*Generated: 2025-11-18 08:04:21*
