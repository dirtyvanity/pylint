Add the ``calls-that-need-assignment`` option. A call to one of the listed
functions or methods as a statement on its own now emits
``expression-not-assigned``, e.g. ``text.replace("a", "b")`` with
``builtins.str.replace`` configured. The option is empty by default.

Closes #7935
