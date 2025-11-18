# Documentation: jamshidian_swaption_engine.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/swaption/jamshidian_swaption_engine.pyx`
- **Size:** 1,112 bytes (27 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 27

## Source Code

```cython
# Copyright (C) 2015, Enthought Inc
# Copyright (C) 2015, Patrick Hénaff
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the license for more details.

from quantlib.handle cimport Handle, shared_ptr, static_pointer_cast
cimport quantlib.pricingengines._pricing_engine as _pe
cimport quantlib.models.shortrate._onefactor_model as _ofm

from quantlib.pricingengines.engine cimport PricingEngine
from . cimport _jamshidian_swaption_engine as _jse

from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from quantlib.models.shortrate.onefactor_model cimport OneFactorAffineModel


cdef class JamshidianSwaptionEngine(PricingEngine):

    def __init__(self, OneFactorAffineModel model not None,
                 HandleYieldTermStructure ts=HandleYieldTermStructure()):

        self._thisptr.reset(new _jse.JamshidianSwaptionEngine(
                static_pointer_cast[_ofm.OneFactorAffineModel](model._thisptr),
                ts.handle))

```

## Detailed Analysis

### Classes Defined

- `JamshidianSwaptionEngine`

### Functions/Methods

- `__init__()`

## Keywords Extracted

11 keywords identified (see `jamshidian_swaption_engine.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Handle`
- `HandleYieldTermStructure`
- `OneFactorAffineModel`
- `PricingEngine`
- `_jamshidian_swaption_engine`
- `quantlib.handle`
- `quantlib.models.shortrate._onefactor_model`
- `quantlib.models.shortrate.onefactor_model`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.pricingengines.engine`
- `quantlib.termstructures.yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
