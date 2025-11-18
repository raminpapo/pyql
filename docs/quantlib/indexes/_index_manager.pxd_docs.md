# Documentation: _index_manager.pxd

## File Metadata

- **Path:** `quantlib/indexes/_index_manager.pxd`
- **Size:** 625 bytes (19 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 19

## Source Code

```cython
include '../types.pxi'

from quantlib.time._date cimport Date
from libcpp cimport bool
from libcpp.string cimport string
from libcpp.vector cimport vector
from quantlib._time_series cimport TimeSeries

cdef extern from "ql/indexes/indexmanager.hpp" namespace "QuantLib":
    cdef cppclass IndexManager:
        bool hasHistory(const string& name)
        TimeSeries[Real] getHistory(string& name) const
        void setHistory(string& name, TimeSeries[Real]&)
        vector[string] histories()
        void clearHistory(const string name)
        void clearHistories()
        @staticmethod
        IndexManager& instance()

```

## Detailed Analysis

### Classes Defined

- `IndexManager`

## Keywords Extracted

3 keywords identified (see `_index_manager.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `TimeSeries`
- `bool`
- `libcpp`
- `libcpp.string`
- `libcpp.vector`
- `quantlib._time_series`
- `quantlib.time._date`
- `string`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
