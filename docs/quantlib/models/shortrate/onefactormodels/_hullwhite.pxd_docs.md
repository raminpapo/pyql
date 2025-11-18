# Documentation: _hullwhite.pxd

## File Metadata

- **Path:** `quantlib/models/shortrate/onefactormodels/_hullwhite.pxd`
- **Size:** 1,082 bytes (28 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 28

## Source Code

```cython
# Copyright (C) 2015, Enthought Inc
# Copyright (C) 2015, Patrick Henaff
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the license for more details.

from quantlib.types cimport Rate, Real, Time
from quantlib.handle cimport Handle
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib.option cimport OptionType
from ._vasicek cimport Vasicek
from ..._model cimport TermStructureConsistentModel

cdef extern from 'ql/models/shortrate/onefactormodels/hullwhite.hpp' namespace 'QuantLib' nogil:

    cdef cppclass HullWhite(Vasicek, TermStructureConsistentModel):
        HullWhite(
            Handle[YieldTermStructure]& termStructure,
            Real a, Real sigma) except +

        @staticmethod
        Rate convexityBias(Real futurePrice,
                           Time t,
                           Time T,
                           Real sigma,
                           Real a) except +

```

## Detailed Analysis

### Classes Defined

- `HullWhite`

## Keywords Extracted

11 keywords identified (see `_hullwhite.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..._model`
- `._vasicek`
- `Handle`
- `OptionType`
- `Rate`
- `TermStructureConsistentModel`
- `Vasicek`
- `YieldTermStructure`
- `quantlib.handle`
- `quantlib.option`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
