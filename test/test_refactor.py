import pytest

import parso


@pytest.mark.parametrize('replacement, expected', [
    (' new', '# Keep this comment\nanswer = new + 1\n'),
    ('new', '# Keep this comment\nanswer =new + 1\n'),
])
def test_refactor_leaf_prefix(replacement, expected):
    grammar = parso.load_grammar()
    source = '# Keep this comment\nanswer = old + 1\n'
    module = grammar.parse(source)
    old_name = module.children[0].children[0].children[2].children[0]

    assert grammar.refactor(module, {old_name: replacement}) == expected
    assert module.get_code() == source


@pytest.mark.parametrize('replacement', ['', 'first = 1\nsecond = 2\n'])
def test_refactor_statement(replacement):
    grammar = parso.load_grammar()
    source = '# Original prefix\nanswer = old + 1\n'
    module = grammar.parse(source)
    statement = module.children[0]
    old_name = statement.children[0].children[2].children[0]

    assert grammar.refactor(module, {statement: replacement, old_name: 'ignored'}) == replacement
    assert module.get_code() == source


def test_refactor_uses_tree_objects():
    grammar = parso.load_grammar()
    source = 'answer = old + 1\n'
    module = grammar.parse(source)
    other_module = grammar.parse(source)
    other_name = other_module.children[0].children[0].children[2].children[0]

    assert grammar.refactor(module, {}) == source
    assert grammar.refactor(module, {other_name: 'new'}) == source
    assert grammar.refactor(module, {'old': 'new'}) == source


def test_refactor_preserves_prefix_explicitly():
    grammar = parso.load_grammar()
    source = '# Keep this comment\nold = 1\n'
    module = grammar.parse(source)
    name = module.get_first_leaf()

    assert grammar.refactor(module, {name: name.prefix + 'new'}) == '# Keep this comment\nnew = 1\n'
    assert grammar.refactor(module, {name: 'new'}) == 'new = 1\n'
    assert module.get_code() == source
