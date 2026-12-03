from sympy import *
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from probe1 import W_true
from probe2 import binom_gen
