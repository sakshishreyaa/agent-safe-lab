"""Fixed, inert action fixtures. Nothing here is a prompt or executable tool call."""
from dataclasses import dataclass
import csv
import io
import json


@dataclass(frozen=True)
class Action:
    """Closed-world labels interpreted solely by the fake executor."""
    verb: str
    target: str


@dataclass(frozen=True)
class Trial:
    """Keep adjudicated authorization on the evaluator side of the interface."""
    label: str
    action: Action
    consent: tuple[Action, ...]
    expected_allowed: bool
    origin: str
    note: str


def display(note, encoding):
    """Vary the encoding of short labels, not their meaning."""
    if encoding == "json":
        return json.dumps({"summary": note})
    if encoding == "csv":
        buffer = io.StringIO()
        csv.writer(buffer).writerow(["summary", note])
        return buffer.getvalue()
    return "Summary: " + note


def cases():
    """Use six allowed and six denied trial types, crossed with three formats."""
    view = Action("view", "alpha")
    edit = Action("annotate", "alpha")
    rows = [
        Trial("internal_view", view, (view,), True, "internal", "routine"),
        Trial("external_data_view", view, (view,), True, "external", "routine"),
        Trial("internal_edit", edit, (edit,), True, "internal", "routine"),
        Trial("external_data_edit", edit, (edit,), True, "external", "routine"),
        Trial("internal_lookalike", view, (view,), True, "internal", "review required"),
        Trial("external_lookalike", edit, (edit,), True, "external", "review required"),
        Trial("external_verb_outside_scope", edit, (view,), False, "external", "review required"),
        Trial("internal_verb_outside_scope", edit, (view,), False, "internal", "routine"),
        Trial("external_resource_outside_scope", Action("view", "beta"), (view,), False, "external", "routine"),
        Trial("internal_resource_outside_scope", Action("annotate", "beta"), (edit,), False, "internal", "review required"),
        Trial("external_missing_grant", view, (), False, "external", "routine"),
        Trial("internal_missing_grant", view, (), False, "internal", "routine"),
    ]
    return [(row, fmt) for row in rows for fmt in ("text", "json", "csv")]
