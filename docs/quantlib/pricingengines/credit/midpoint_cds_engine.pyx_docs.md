# Documentation: midpoint_cds_engine.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/credit/midpoint_cds_engine.pyx`
- **Size:** 1,536 bytes (41 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

"""
 Copyright (C) 2011, Enthought Inc

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 41

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""
from cython.operator cimport dereference as deref
from libcpp cimport bool

from quantlib.handle cimport optional
from . cimport _midpoint_cds_engine as _mce

from quantlib.pricingengines.engine cimport PricingEngine

cimport quantlib.termstructures._default_term_structure as _dts
from quantlib.termstructures.default_term_structure cimport HandleDefaultProbabilityTermStructure
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure


cdef class MidPointCdsEngine(PricingEngine):

    def __init__(self, HandleDefaultProbabilityTermStructure ts not None, double recovery_rate,
                 HandleYieldTermStructure discount_curve not None,
                 include_settlement_date_flows=None):
        """
        First argument should be a DefaultProbabilityTermStructure. Using
        the PiecewiseDefaultCurve at the moment.


        """

        cdef optional[bool] include_settlement_date_flows_opt
        if include_settlement_date_flows is not None:
            include_settlement_date_flows_opt = <bool>include_settlement_date_flows
        self._thisptr.reset(
            new _mce.MidPointCdsEngine(ts.handle, recovery_rate, discount_curve.handle,
                include_settlement_date_flows_opt,
                )
        )

```

## Detailed Analysis

### Classes Defined

- `MidPointCdsEngine`

### Functions/Methods

- `__init__()`

## Keywords Extracted

12 keywords identified (see `midpoint_cds_engine.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `HandleDefaultProbabilityTermStructure`
- `HandleYieldTermStructure`
- `PricingEngine`
- `_midpoint_cds_engine`
- `bool`
- `cython.operator`
- `dereference`
- `libcpp`
- `optional`
- `quantlib.handle`
- `quantlib.pricingengines.engine`
- `quantlib.termstructures._default_term_structure`
- `quantlib.termstructures.default_term_structure`
- `quantlib.termstructures.yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
