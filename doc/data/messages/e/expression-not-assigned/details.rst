A call on its own is not reported, because a function can be called for its
side effects. To report calls whose return value must be used, list the
functions and methods in the ``calls-that-need-assignment`` option, using the
complete name of their definition, e.g. ``builtins.str.replace``. This can
differ from the name used to call them: ``os.path.join`` is defined as
``posixpath.join`` or ``ntpath.join``.

The callee is found by inference, so a call that pylint cannot infer, such as a
method of an unannotated parameter, is not reported. To keep the check cheap,
only calls whose name matches the last part of a configured name are inferred,
so a function called through another name (``strip = text.strip``) is not
reported either, except for ``from module import function as alias``. A call
that is the only statement of a ``try`` body is not reported, because it can be
there for the exception it raises.
