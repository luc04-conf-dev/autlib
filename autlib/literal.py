from __future__ import annotations
from typing import Any, Mapping, Sequence

from .errors import AmbiguityError

# Small set of words considered "too vague" for literal interpretation.
_AMBIGUOUS_WORDS = {
    "isso",
    "isso aí",
    "ali",
    "aqui",
    "coisa",
    "aquilo",
    "lá",
    "ele",
    "ela",
    "aquele",
}


def literal(statement: str, context: Mapping[str, Any] | None = None) -> str:
    """Enforce extreme literalness: reject vague references.

    If the statement contains pronouns or vague tokens (like "isso", "ali"),
    an AmbiguityError is raised explaining which tokens lack definition.

    Optionally a `context` mapping can be provided to resolve explicit
    references (not pronouns) — this library intentionally refuses to
    resolve pronouns: they must be spelled out.
    """
    if not isinstance(statement, str):
        raise TypeError("statement must be a string")

    lowered = statement.lower()
    found: list[str] = []
    for w in _AMBIGUOUS_WORDS:
        if w in lowered:
            found.append(w)

    if found:
        joined = ", ".join(sorted(found))
        msg = (
            "Termos ambíguos detectados: " + joined + ".\n"
            "Se for preciso, forneça nomes concretos em vez de pronomes ou 'isso'."
        )
        raise AmbiguityError(msg)

    # If nothing ambiguous, return the statement unchanged to be used by the caller.
    return statement
