"""公開 API の約束(d-06)。

pyn の外のパッケージ(物理の層を分けた ppyn など)が使ってよい名前を、ここで固定する。
ここにある名前を消したり、呼び方を変えたりするのは互換性を壊す変更で、版の先頭の数字を上げる。
足すのは自由。外のパッケージがほかの名前を使いたくなったら、先にここに足して公開する。
"""

from __future__ import annotations

import inspect

import pyn
import pyn.cli
import pyn.guardrails

#: `import pyn` で使える名前。`pyn.__all__` に挙げた名前は、すべて公開 API である(2.0.0 の時点)
TOP_LEVEL = (
    "CANONICAL_VERSION", "Candidate", "Finding", "diagnose", "report",
    "PynError", "PynIndentError", "PynRefError", "PynSyntaxError", "PynValidationError",
    "apply_patch", "assign_ids", "PynSchemaError", "build_schema", "canonicalize", "comment_lines",
    "detect_projection", "dumps", "edges", "extract_refs", "index_by_id", "iter_nodes", "loads",
    "new_doc", "new_node", "parse", "render_html", "render_md", "to_pyn", "to_pyn_a", "to_pyn_b",
    "load_schema", "validate_refs", "validate_schema",
)

#: 文書を安全検査に通してから読むための名前(`pyn.guardrails`)
GUARDRAILS = ("MAX_BYTES", "SecurityError", "inspect_bytes", "safe_read")


def test_every_name_in_all_resolves():
    for name in pyn.__all__:
        assert hasattr(pyn, name), name


def test_top_level_names_are_exported():
    for name in TOP_LEVEL:
        assert name in pyn.__all__, name


def test_guardrails_names_exist():
    for name in GUARDRAILS:
        assert hasattr(pyn.guardrails, name), name
    assert isinstance(pyn.guardrails.MAX_BYTES, int)
    assert issubclass(pyn.guardrails.SecurityError, Exception)
    assert "root" in inspect.signature(pyn.guardrails.safe_read).parameters
    assert pyn.guardrails.inspect_bytes(b'spec s "t":\n  k: v\n').startswith("spec s")


def test_use_utf8_stdio_takes_no_arguments():
    sig = inspect.signature(pyn.cli.use_utf8_stdio)
    assert all(p.default is not inspect.Parameter.empty for p in sig.parameters.values())


def test_version_is_a_string():
    assert isinstance(pyn.__version__, str) and pyn.__version__.count(".") == 2
