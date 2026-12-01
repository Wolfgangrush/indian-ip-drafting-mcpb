# Sample Cases — Reviewer Examples

Three anonymised fact patterns. All party names are placeholders.

## Example 1 — trademark-infringement-suit

> *"Use the connector to draft a trademark infringement suit (Trademark infringement suit under Sections 27, 29, 134 Trade Marks Act 1999). Use anonymised placeholders for party names and figures."*

Tool sequence: get_agent_instructions() → list_case_types() → create_case_folder("trademark-infringement-suit") → save_artifact(..., "inputs/01-source.txt", ...) → save_artifact(..., "case-config.md", ...) → get_case_type_format("trademark-infringement-suit") → get_pleading_base() → get_agent_instructions("reader") → save_artifact(..., "case-facts.md", ...) → get_agent_instructions("format") → save_artifact(..., "format-shell.md", ...) → get_agent_instructions("drafter") → save_artifact(..., "draft-v1.md", ...) → save_draft_as_docx(..., "draft-v1.docx") → get_agent_instructions("verifier") → save_artifact(..., "verification-report.md", ...) → get_agent_instructions("refiner") → save_artifact(..., "draft-v2.md", ...) → save_draft_as_docx(..., "draft-v2.docx") → get_agent_instructions("overseer") → save_artifact(..., "opposing-notes.md", ...) → save_artifact(..., "final-draft.md", ...) → save_draft_as_docx(..., "final-draft.docx")

## Example 2 — trademark-rectification-application

> *"Use the connector to draft a trademark rectification application (Rectification application before HC IP Division / Registrar of Trade Marks). Use anonymised placeholders for party names and figures."*

Tool sequence: get_agent_instructions() → list_case_types() → create_case_folder("trademark-rectification-application") → save_artifact(..., "inputs/01-source.txt", ...) → save_artifact(..., "case-config.md", ...) → get_case_type_format("trademark-rectification-application") → get_pleading_base() → get_agent_instructions("reader") → save_artifact(..., "case-facts.md", ...) → get_agent_instructions("format") → save_artifact(..., "format-shell.md", ...) → get_agent_instructions("drafter") → save_artifact(..., "draft-v1.md", ...) → save_draft_as_docx(..., "draft-v1.docx") → get_agent_instructions("verifier") → save_artifact(..., "verification-report.md", ...) → get_agent_instructions("refiner") → save_artifact(..., "draft-v2.md", ...) → save_draft_as_docx(..., "draft-v2.docx") → get_agent_instructions("overseer") → save_artifact(..., "opposing-notes.md", ...) → save_artifact(..., "final-draft.md", ...) → save_draft_as_docx(..., "final-draft.docx")

## Example 3 — copyright-infringement-suit

> *"Use the connector to draft a copyright infringement suit (Copyright infringement suit under Section 55 Copyright Act 1957). Use anonymised placeholders for party names and figures."*

Tool sequence: get_agent_instructions() → list_case_types() → create_case_folder("copyright-infringement-suit") → save_artifact(..., "inputs/01-source.txt", ...) → save_artifact(..., "case-config.md", ...) → get_case_type_format("copyright-infringement-suit") → get_pleading_base() → get_agent_instructions("reader") → save_artifact(..., "case-facts.md", ...) → get_agent_instructions("format") → save_artifact(..., "format-shell.md", ...) → get_agent_instructions("drafter") → save_artifact(..., "draft-v1.md", ...) → save_draft_as_docx(..., "draft-v1.docx") → get_agent_instructions("verifier") → save_artifact(..., "verification-report.md", ...) → get_agent_instructions("refiner") → save_artifact(..., "draft-v2.md", ...) → save_draft_as_docx(..., "draft-v2.docx") → get_agent_instructions("overseer") → save_artifact(..., "opposing-notes.md", ...) → save_artifact(..., "final-draft.md", ...) → save_draft_as_docx(..., "final-draft.docx")

## Notes for the reviewer

- All examples use placeholders.
- No external API keys / accounts required.
- `save_draft_as_docx` requires `pandoc`.
- Case documents loaded into a session are sent to the AI model you use (Claude or Gemini), which sees real names, numbers, and figures; `[Placeholder]` labels in `case-facts.md` are a drafting aid, NOT a privacy control. Remove or mask client identifiers before loading documents if confidentiality requires it (or use the separate `pseudonymisation-gateway` repository manually).

---

## Synthetic case folder for Anthropic reviewer

A fully-fictional, AAAK-pseudonymised case folder is bundled at:

`SAMPLE-CASES/synthetic-trademark-infringement-suit/`

It contains 3 source documents (.docx) plus a `case-facts-background.md` narrative.

**To exercise the pipeline end-to-end**, point `read_case_folder(path)` at this folder and follow the orchestration script returned by `get_agent_instructions()`. The Reader stage will extract facts, the Format stage will load the case-type SKILL.md template, and the remaining four agents (Drafter → Verifier → Refiner → Overseer) will produce `final-draft.docx`.

All identifiers in the bundled documents are structural `[Placeholder]` labels used as a drafting aid (not a privacy control). This connector performs no automated pseudonymisation or local re-substitution; any documents you load are sent to the AI model you use (Claude or Gemini).

