# Documentation: _vasicek.pxd

## File Metadata

- **Path:** `quantlib/models/shortrate/onefactormodels/_vasicek.pxd`
- **Size:** 746 bytes (27 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 27

## Source Code

```cython
#
# Copyright (C) 2015, Enthought Inc
# Copyright (C) 2015, Patrick Henaff
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the license for more details.

from quantlib.types cimport Rate, Real

from quantlib.models.shortrate._onefactor_model cimport OneFactorAffineModel

cdef extern from 'ql/models/shortrate/onefactormodels/vasicek.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Vasicek(OneFactorAffineModel):
        Vasicek(Rate r0, Real a, Real b, Real sigma, Real Lambda) except +

        Real a()

        Real b()

        Real Lambda 'lambda'()

        Real sigma()

        Real r0()

```

## Detailed Analysis

### Classes Defined

- `Vasicek`

## Keywords Extracted

11 keywords identified (see `_vasicek.pxd_kw.md`)

## Related Files

**Imported modules:**

- `OneFactorAffineModel`
- `Rate`
- `quantlib.models.shortrate._onefactor_model`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
