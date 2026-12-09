"""Generate the Data Landscape dictionary from the LinkML schema.

Writes one Markdown page describing every field of the Landscape class, with the
permissible values of each field that takes them. The page is the reference that
the Data Landscape help guide points at, so it names fields by their titles, the
wording a contributor sees in the form, and keeps the schema's own key beside
each one for anyone working against the Curator or Synapse route.

Lists longer than COLLAPSE_OVER are folded behind a summary so the page stays
scannable; GitHub renders the <details> element, as does MkDocs.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from linkml_runtime import SchemaView
from linkml_runtime.linkml_model.meta import SlotDefinition

CLASS_NAME = "Landscape"
COLLAPSE_OVER = 40


def titleize(name: str) -> str:
    """A readable label for a slot or value that carries no title of its own."""
    return name.replace("_", " ").strip().capitalize()


def cell(text: str | None) -> str:
    """One line of Markdown, safe inside a table cell."""
    if not text:
        return ""
    collapsed = " ".join(text.split())
    return collapsed.replace("|", "\\|")


def value_rows(enum) -> list[tuple[str, str, str]]:
    """Each permissible value as (title, key, description)."""
    rows = []
    for key, pv in (enum.permissible_values or {}).items():
        rows.append((pv.title or titleize(key), key, pv.description or ""))
    return rows


def render_values(enum) -> str:
    """An enum's values as a table, folded behind a summary when long."""
    rows = value_rows(enum)
    if not rows:
        return "_No values are defined for this field._\n"

    has_description = any(description for _, _, description in rows)
    header = (
        "| Value | Schema key | Description |\n| --- | --- | --- |\n"
        if has_description
        else "| Value | Schema key |\n| --- | --- |\n"
    )
    body = "".join(
        f"| {cell(title)} | `{key}` | {cell(description)} |\n"
        if has_description
        else f"| {cell(title)} | `{key}` |\n"
        for title, key, description in rows
    )
    table = header + body

    if len(rows) > COLLAPSE_OVER:
        return (
            f"<details>\n<summary>{len(rows)} values — click to expand</summary>\n\n"
            f"{table}\n</details>\n"
        )
    return table


def field_range(view: SchemaView, slot: SlotDefinition) -> tuple[str, object | None]:
    """The slot's range as a label, with its enum definition when it has one."""
    enum = view.get_enum(slot.range)
    if enum:
        return enum.name, enum
    return slot.range or "string", None


def render(view: SchemaView) -> str:
    """The dictionary page."""
    landscape = view.get_class(CLASS_NAME)
    slots = [view.induced_slot(name, CLASS_NAME) for name in landscape.slots]
    version = view.schema.version or "unversioned"

    out: list[str] = []
    out.append("# Data Landscape dictionary\n")
    out.append(
        "\nEvery field of the Data Landscape, and the values each one accepts. "
        "For how to fill the landscape in, see "
        "[How to Complete Data Landscape]"
        "(https://help.namhub.org/help/how-to-complete-data-landscape).\n"
    )
    out.append(
        f"\nGenerated from the NAMHub schema, version {version}. "
        "Edit the schema rather than this page.\n"
    )

    out.append("\n## Fields\n\n")
    out.append("| Field | Required | Values | Description |\n")
    out.append("| --- | --- | --- | --- |\n")
    for slot in slots:
        title = slot.title or titleize(slot.name)
        required = "Yes" if slot.required else ""
        label, enum = field_range(view, slot)
        if enum:
            anchor = title.lower().replace(" ", "-")
            values = f"[{len(value_rows(enum))} values](#{anchor})"
        else:
            values = "Free text" if label == "string" else label
        if slot.multivalued:
            values += ", several permitted"
        out.append(
            f"| **{cell(title)}** | {required} | {values} | {cell(slot.description)} |\n"
        )

    with_values = [(s, e) for s in slots for _, e in [field_range(view, s)] if e]
    if with_values:
        out.append("\n## Fields with a fixed list of values\n")
        for slot, enum in with_values:
            title = slot.title or titleize(slot.name)
            out.append(f"\n### {title}\n")
            out.append(f"\n`{slot.name}` · {len(value_rows(enum))} values\n")
            if slot.description:
                out.append(f"\n{slot.description.strip()}\n")
            out.append("\n")
            out.append(render_values(enum))

    return "".join(out)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schema", type=Path, help="Path to namhub.yaml")
    parser.add_argument("-o", "--output", type=Path, help="File to write; default stdout")
    args = parser.parse_args()

    page = render(SchemaView(str(args.schema)))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(page, encoding="utf-8")
    else:
        print(page, end="")


if __name__ == "__main__":
    main()
