# Documentation: _instrument.pxd

## File Metadata

- **Path:** `quantlib/_instrument.pxd`
- **Size:** 582 bytes (18 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 18

## Source Code

```cython
from quantlib.types cimport Real

from quantlib.handle cimport shared_ptr
from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.time._date cimport Date
from libcpp.string cimport string
from libcpp cimport bool

cdef extern from 'ql/instrument.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Instrument:
        Instrument()
        bool isExpired()
        Real NPV() except +
        Real errorEstimate() except +
        Date& valuationDate() except +
        void setPricingEngine(shared_ptr[PricingEngine]&)
        T result[T](const string& tag)

```

## Detailed Analysis

### Classes Defined

- `Instrument`

## Keywords Extracted

4 keywords identified (see `_instrument.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `PricingEngine`
- `Real`
- `bool`
- `libcpp`
- `libcpp.string`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.time._date`
- `quantlib.types`
- `shared_ptr`
- `string`

---
*Generated: 2025-11-18 08:04:21*
