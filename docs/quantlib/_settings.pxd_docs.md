# Documentation: _settings.pxd

## File Metadata

- **Path:** `quantlib/_settings.pxd`
- **Size:** 837 bytes (25 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 3
- Lines of code: 25

## Source Code

```cython
from quantlib.handle cimport shared_ptr
from quantlib._observable cimport Observable
from quantlib.time._date cimport Date
from libcpp cimport bool
from .handle cimport optional

cdef extern from "ql/settings.hpp" namespace "QuantLib" nogil:
    cdef cppclass Settings:
        cppclass DateProxy:
            DateProxy()
            DateProxy& operator=(const Date&)
            DateProxy& assign_date "operator="(const Date&)
        DateProxy evaluationDate()
        shared_ptr[Observable] evaluationDate1 "evaluationDate" ()
        void anchorEvaluationDate()
        void resetEvaluationDate()
        bool& includeReferenceDateEvents()
        bool& enforcesTodaysHistoricFixings()
        optional[bool]& includeTodaysCashFlows()
        @staticmethod
        Settings& instance()

    cdef cppclass SavedSettings:
        pass

```

## Detailed Analysis

### Classes Defined

- `Settings`
- `DateProxy`
- `SavedSettings`

## Keywords Extracted

5 keywords identified (see `_settings.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.handle`
- `Date`
- `Observable`
- `bool`
- `libcpp`
- `optional`
- `quantlib._observable`
- `quantlib.handle`
- `quantlib.time._date`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
