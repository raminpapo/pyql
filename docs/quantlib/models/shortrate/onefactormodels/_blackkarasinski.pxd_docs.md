# Documentation: _blackkarasinski.pxd

## File Metadata

- **Path:** `quantlib/models/shortrate/onefactormodels/_blackkarasinski.pxd`
- **Size:** 476 bytes (11 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 11

## Source Code

```cython
from quantlib.types cimport Real
from quantlib.models.shortrate._onefactor_model cimport OneFactorModel
from quantlib.handle cimport Handle, shared_ptr
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure

cdef extern from 'ql/models/shortrate/onefactormodels/blackkarasinski.hpp' namespace 'QuantLib':

    cdef cppclass BlackKarasinski(OneFactorModel):

        BlackKarasinski(Handle[YieldTermStructure] termStructure, Real a, Real sigma) except +

```

## Detailed Analysis

### Classes Defined

- `BlackKarasinski`

## Keywords Extracted

3 keywords identified (see `_blackkarasinski.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Handle`
- `OneFactorModel`
- `Real`
- `YieldTermStructure`
- `quantlib.handle`
- `quantlib.models.shortrate._onefactor_model`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
