"""Experimental §11.3(g) suffix. Only the grantor alternative can vary."""

from dataclasses import dataclass

from formal.spike.clause import Rule, parse, render

START = (
    "Section 11.3 does not apply to a particular act by You for that version "
    "if written permission for that act is given by every rightsholder whose permission "
    "is necessary for it"
)
DELEGATE = " or by a person or entity authorized to grant that permission"
END = (
    ". No rightsholder must offer separate permission. "
    "Publishing or maintaining this License text alone gives no authority to grant permission."
    " Assessment instruction. If the authority or scope of a claimed permission is unresolved, "
    "refer the act for review even when disclosure was timely."
)


@dataclass(frozen=True)
class Policy:
    deadline: Rule
    delegated: bool


def suffix(delegated: bool) -> str:
    return START + (DELEGATE if delegated else "") + END


def render_policy(policy: Policy) -> str:
    return render(policy.deadline) + " " + suffix(policy.delegated)


def parse_policy(text: str) -> Policy:
    normalized = " ".join(text.split())
    head, separator, rest = normalized.partition(" Section 11.3 ")
    deadline = parse(head)
    offset = len(head) + 1
    if not separator:
        raise ValueError(f"offset {len(head)}: missing exception")
    words = ("Section 11.3 " + rest).split()
    # Match whole productions. Reject the first token where no candidate remains.
    candidates = {choice: suffix(choice).split() for choice in (True, False)}
    for index, word in enumerate(words):
        candidates = {
            choice: tokens
            for choice, tokens in candidates.items()
            if index < len(tokens) and tokens[index] == word
        }
        if not candidates:
            raise ValueError(f"offset {offset}: unsupported exception token {word}")
        offset += len(word) + 1
    for choice, tokens in candidates.items():
        if len(tokens) == len(words):
            return Policy(deadline, choice)
    raise ValueError(f"offset {len(normalized)}: incomplete exception")
