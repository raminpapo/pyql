# Documentation: object_registry.py

## File Metadata

- **Path:** `quantlib/util/object_registry.py`
- **Size:** 778 bytes (27 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

""" Registry of objects by name.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 27

## Source Code

```python
import tabulate

class ObjectRegistry(object):
    """ Registry of objects by name. """

    def __init__(self, name):

        self._name = name
        self._lookup = dict()

    def help(self):
        table = tabulate.tabulate(
            [[k, str(v)] for k, v in self._lookup.items()], headers=['Name', self._name.capitalize()]
        )
        help_str = "Valid names are:\n\n{0}".format(table)
        return help_str

    def from_name(self, name):
        """ Returns an instance for the given code. """
        if name not in self._lookup:
            raise ValueError('Unkown name {} in registry'.format(name))
        return self._lookup[name]

    def register(self, name, calendar):
        if name not in self._lookup:
            self._lookup[name] = calendar

```

## Detailed Analysis

### Classes Defined

- `ObjectRegistry`

### Functions/Methods

- `__init__()`
- `help()`
- `from_name()`
- `register()`

## Keywords Extracted

5 keywords identified (see `object_registry.py_kw.md`)

## Related Files

**Imported modules:**

- `tabulate`

---
*Generated: 2025-11-18 08:04:21*
