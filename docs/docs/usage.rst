.. include:: ../global.rst

Usage
=====

|parso| works around grammars. You can simply create Python grammars by calling
:py:func:`parso.load_grammar`. Grammars (with a custom tokenizer and custom parser trees)
can also be created by directly instantiating :py:func:`parso.Grammar`. More information
about the resulting objects can be found in the :ref:`parser tree documentation
<parser-tree>`.

The simplest way of using parso is without even loading a grammar
(:py:func:`parso.parse`):

.. sourcecode:: python

   >>> import parso
   >>> parso.parse('foo + bar')
   <Module: @1-1>

Loading a Grammar
-----------------

Typically if you want to work with one specific Python version, use:

.. autofunction:: parso.load_grammar

Grammar methods
---------------

You will get back a grammar object that you can use to parse code and find
issues in it:

.. autoclass:: parso.Grammar
    :members:
    :undoc-members:


Refactoring source code
-----------------------

Use :py:meth:`parso.Grammar.refactor` to render a tree with selected nodes or
leaves replaced by source strings. The mapping keys must be the actual objects
from the tree being rendered, not names or source positions. The method returns
a string and does not change the original tree.

For example, replace a name while preserving its leading whitespace:

.. code-block:: python

   >>> grammar = parso.load_grammar()
   >>> module = grammar.parse('answer = old + 1\n')
   >>> assignment = module.children[0].children[0]
   >>> old_name = assignment.children[2].children[0]
   >>> replacements = {old_name: old_name.prefix + 'new'}
   >>> new_code = grammar.refactor(module, replacements)
   >>> new_code
   'answer = new + 1\n'
   >>> module.get_code()
   'answer = old + 1\n'

Unmapped leaves keep their code and prefixes, including comments. Replacement
strings are inserted verbatim: a leaf's prefix is not added automatically, and
replacing a whole node also replaces the prefixes belonging to its children.
Include any whitespace or comments that should remain in the replacement text.

To delete a statement, map its node to ``''``. To replace a statement with
several statements, map it to the complete new source text, including newlines
and indentation. If both a node and one of its children are mapped, only the
node's replacement is used, since its children are not visited.

The replacement text is not parsed or checked for valid Python syntax. Parse
the returned string separately if you need to inspect or edit the new tree.


Error Retrieval
---------------

|parso| is able to find multiple errors in your source code. Iterating through
those errors yields the following instances:

.. autoclass:: parso.normalizer.Issue
    :members:
    :undoc-members:


Utility
-------

|parso| also offers some utility functions that can be really useful:

.. autofunction:: parso.parse
.. autofunction:: parso.split_lines
.. autofunction:: parso.python_bytes_to_unicode


Used By
-------

- jedi_ (which is used by IPython and a lot of editor plugins).
- mutmut_ (mutation tester)


.. _jedi: https://github.com/davidhalter/jedi
.. _mutmut: https://github.com/boxed/mutmut
