A call on its own is not reported, because a function can be called for its
side effects. To report calls whose return value must be used, list the
functions and methods in the ``calls-that-need-assignment`` option, using the
complete name of their definition, e.g. ``builtins.str.replace``. The callee
is found by inference, so a call that pylint cannot infer, such as a method of
an unannotated parameter, is not reported.
