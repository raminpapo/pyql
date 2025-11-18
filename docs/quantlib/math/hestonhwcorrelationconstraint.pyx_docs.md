# Documentation: hestonhwcorrelationconstraint.pyx

## File Metadata

- **Path:** `quantlib/math/hestonhwcorrelationconstraint.pyx`
- **Size:** 793 bytes (21 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 21

## Source Code

```cython
# Copyright (C) 2015, Enthought Inc
# Copyright (C) 2015, Patrick Henaff
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the license for more details.

from quantlib.handle cimport shared_ptr
from quantlib.math.optimization cimport Constraint
from . cimport _optimization as _opt
from . cimport _hestonhwcorrelationconstraint as _hhw

cdef class HestonHullWhiteCorrelationConstraint(Constraint):

    def __init__(self, double equity_short_rate_corr):
        self._thisptr = shared_ptr[_opt.Constraint](
            _hhw.constraint_factory(equity_short_rate_corr))

    def __str__(self):
        return 'Heston/Hull-White correlation constraint'

```

## Detailed Analysis

### Classes Defined

- `HestonHullWhiteCorrelationConstraint`

### Functions/Methods

- `__init__()`
- `__str__()`

## Keywords Extracted

12 keywords identified (see `hestonhwcorrelationconstraint.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Constraint`
- `_hestonhwcorrelationconstraint`
- `_optimization`
- `quantlib.handle`
- `quantlib.math.optimization`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
