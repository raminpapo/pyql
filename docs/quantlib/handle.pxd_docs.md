# Documentation: handle.pxd

## File Metadata

- **Path:** `quantlib/handle.pxd`
- **Size:** 1,514 bytes (52 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 5
- Functions/Methods: 9
- Lines of code: 52

## Source Code

```cython
from libcpp cimport bool

cdef extern from 'ql/shared_ptr.hpp' namespace 'QuantLib::ext' nogil:

    cdef cppclass shared_ptr[T]:
        shared_ptr()
        shared_ptr(T*)
        shared_ptr(shared_ptr[T]&)
        T* get()
        T& operator*()
        void reset(T*)
        bool operator bool()
        shared_ptr[T]& operator=[Y](const shared_ptr[Y]& ptr)
        bool operator!()

    shared_ptr[T] make_shared[T](...)
    shared_ptr[T] static_pointer_cast[T](...)
    shared_ptr[T] dynamic_pointer_cast[T](...)

cdef extern from 'ql/optional.hpp' namespace 'QuantLib::ext' nogil:
    cdef cppclass nullopt_t:
        nullopt_t()

    cdef nullopt_t nullopt

    cdef cppclass optional[T]:
        optional()
        optional(nullopt_t)
        optional(const T&) except +
        T& value()
        T& value_or[U](U& default_value)
        bool operator!()
        optional& operator=(optional&)

    optional[T] make_optional[T](...) except +

cdef extern from 'ql/handle.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Handle[T]:
        Handle()
        Handle(shared_ptr[T]&)
        Handle(shared_ptr[T]&, bool registerAsObserver)
        shared_ptr[T]& currentLink()
        bool empty()

    cdef cppclass RelinkableHandle[T](Handle):
        RelinkableHandle()
        RelinkableHandle(T*)
        RelinkableHandle(shared_ptr[T]&)
        RelinkableHandle(shared_ptr[T]&, bool registerAsObserver)
        void linkTo(shared_ptr[T]&)
        void linkTo(shared_ptr[T]&, bool registerAsObserver)

```

## Detailed Analysis

### Classes Defined

- `nullopt_t`

## Keywords Extracted

7 keywords identified (see `handle.pxd_kw.md`)

## Related Files

**Imported modules:**

- `bool`
- `libcpp`

---
*Generated: 2025-11-18 08:04:21*
