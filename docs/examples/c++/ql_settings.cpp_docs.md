# Documentation: ql_settings.cpp

## File Metadata

- **Path:** `examples/c++/ql_settings.cpp`
- **Size:** 317 bytes (14 lines)
- **Language:** cpp
- **Extension:** `.cpp`

## Overview

This is a cpp source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 0
- Lines of code: 14

## Source Code

```cpp
#include <ql/time/date.hpp>
#include <ql/settings.hpp>
using namespace QuantLib;

namespace QL {
    void set_evaluation_date(Date& evaluation_date) {
        Settings::instance().evaluationDate() = evaluation_date;
    }

    Date get_evaluation_date(){
        return Settings::instance().evaluationDate();
    }
}

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `ql_settings.cpp_kw.md`)

## Related Files


**Included files:**

- `ql/settings.hpp`
- `ql/time/date.hpp`

---
*Generated: 2025-11-18 08:04:22*
