# =====================================
# 1. Import complete module
# =====================================

import math

print(math.sqrt(25))
print(math.factorial(5))


# =====================================
# 2. Import specific function
# =====================================

from math import sqrt

print(sqrt(36))


# =====================================
# 3. Import multiple functions
# =====================================

from math import sqrt, ceil, floor

print(sqrt(81))
print(ceil(5.4))
print(floor(5.9))


# =====================================
# 4. Module alias
# =====================================

import math as m

print(m.sqrt(100))


# =====================================
# 5. Function alias
# =====================================

from math import factorial as fact

print(fact(5))


# =====================================
# 6. Import all members
# =====================================

from math import *

print(sqrt(144))
print(pi)


# =====================================
# 7. Handling missing modules
# =====================================

try:
    import example_module

except ModuleNotFoundError:
    print("Module is not installed or available")


# =====================================
# 8. Check module type
# =====================================

import math

print(type(math))
