# Documentation: ql_settings.hpp

## File Metadata

- **Path:** `examples/c++/ql_settings.hpp`
- **Size:** 404 bytes (14 lines)
- **Language:** cpp
- **Extension:** `.hpp`

## Overview

Very simple interface to expose the Settings instance object to Cython.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 0
- Lines of code: 14

## Source Code

```cpp
/* Very simple interface to expose the Settings instance object to Cython.
 *
 * This prevents from creating one interface for each of the classes used in
 * the Settings instance (DateProxy, boost::optional<bool>, etc.)
 */

#include <ql/time/date.hpp>
#include <ql/settings.hpp>

namespace QL {
    QuantLib::Date get_evaluation_date();
    void set_evaluation_date(QuantLib::Date& evaluation_date);
}

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

1 keywords identified (see `ql_settings.hpp_kw.md`)

## Related Files

**Imported modules:**

- `creating`

**Included files:**

- `ql/settings.hpp`
- `ql/time/date.hpp`

---
*Generated: 2025-11-18 08:04:22*
