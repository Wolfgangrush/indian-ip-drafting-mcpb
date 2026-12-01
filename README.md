<div align="center">

<img src="docs/banner.png" width="820"/>

**A six-agent drafting pipeline for India's IP forums — the Trade Marks Registry, the Patent Office, and the IP Divisions of the High Courts.**

Visit the live site: [wolfgangrush.github.io](https://wolfgangrush.github.io)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
&nbsp;![Claude plugin · MCPB](https://img.shields.io/badge/Claude-plugin%20%C2%B7%20MCPB-blue)
&nbsp;![Jurisdiction: India](https://img.shields.io/badge/jurisdiction-India-orange)
&nbsp;![Pipeline: 6 agents](https://img.shields.io/badge/pipeline-6%20agents-purple)

</div>


# wolfgang_rush — Indian IP Drafting

**MCPB Desktop Extension** for Indian advocates using Claude Desktop App. Local MCP server execution. Zero publisher data collection.

> *Also available as a Claude Code Plugin:* *[github.com/Wolfgangrush/indian-ip-drafting](https://github.com/Wolfgangrush/indian-ip-drafting)*

## What this connector does

Trademark, copyright, patent, design + IP-defence drafting for HC IP Divisions post-IPAB-abolition. John Doe / Anton Piller orders, interim injunctions. Six-agent pipeline with a local MCP server (loaded case documents are sent to the AI model you use — Claude or Gemini).

## Case types

- `trademark-infringement-suit` — Trademark infringement suit under Sections 27, 29, 134 Trade Marks Act 1999
- `trademark-rectification-application` — Rectification application before HC IP Division / Registrar of Trade Marks
- `copyright-infringement-suit` — Copyright infringement suit under Section 55 Copyright Act 1957
- `copyright-fair-dealing-defence` — Fair-dealing defence framework under Section 52 Copyright Act
- `patent-infringement-suit` — Patent infringement suit under Sections 104, 108 Patents Act 1970
- `patent-revocation-application` — Patent revocation application under Section 64 Patents Act
- `design-piracy-suit` — Design piracy suit under Section 22 Designs Act 2000
- `passing-off-suit` — Passing-off action (common-law tort)
- `john-doe-anton-piller-order-application` — John Doe / Anton Piller order application
- `interim-injunction-application-ip` — Interim injunction application in IP suits

## Install

1. Claude Desktop App → **Settings → Extensions → Install Extension**
2. Select `wolfgang-indian-ip-drafting.mcpb`
3. Enable

## System requirements

Claude Desktop App ≥ 0.10.0 · Python ≥ 3.10 · `pandoc` for .docx · `pdftotext` for PDF case-files (optional)

## Privacy

Zero publisher data collection. Case documents you load are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures; `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a privacy control. Canonical policy: **<https://wolfgangrush.github.io/privacy/>**


## Architecture · how the six agents work

This connector runs a strict six-agent pipeline orchestrated through the local MCP server:

| Agent | What it does | Output |
|---|---|---|
| **Reader** | Reads every input document. Extracts facts with per-document audit log. Records `[Placeholder]` labels in `case-facts.md` as a drafting aid (NOT a privacy control — see below). Halts if a required statute PDF is missing. | `case-facts.md` |
| **Format** | Loads the case-type-specific skill + case-config + pleading base. Maps Reader's facts into the format placeholders. | `format-shell.md` |
| **Drafter** | Writes the first complete draft — Cause Title, Statutory Opening, Synopsis, Statement of Facts, Grounds, Prayer, Verification, Counsel Block, Index, Annexure List. | `draft-v1.md` + `draft-v1.docx` |
| **Verifier** | Anti-hallucination firewall. Compares draft-v1 against case-facts.md fact-by-fact. Flags hallucinated dates, fabricated citations, unsupported assertions, orphan annexure markers, missing factual basis. | `verification-report.md` |
| **Refiner** | Applies every Verifier flag. Polishes language to formal Indian pleading register. Enforces Registry formatting. Strips AI-style markers. | `draft-v2.md` + `draft-v2.docx` |
| **Overseer** | Reads draft-v2 with opposing-counsel lens. Finds weak prayers, contradictory facts, attackable defects, missing limbs of argument. Suggests hardening. | `opposing-notes.md` + `final-draft.md` + `final-draft.docx` |

The pipeline is **forced by the connector itself** — the `get_agent_instructions()` tool is the mandatory first call when you ask for a draft and returns an 11-step orchestration script that names every agent's tool call. The Drafter cannot legitimately produce final output without the Reader having saved `case-facts.md` first. The `save_artifact` tool's allow-list rejects standalone python-docx or JavaScript generator scripts.

→ **Full pipeline architecture: [wolfgangrush.github.io/mcpb/agents/](https://wolfgangrush.github.io/mcpb/agents/)**

## 🔒 Privacy and drafting placeholders — how data actually flows

This connector does **not** pseudonymise documents: no gateway is called, no three-layer privacy firewall runs, and `save_draft_as_docx` renders the markdown passed to it via `pandoc` without local re-substitution. **The case documents you load are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures.**

When the Reader extracts facts into `case-facts.md`, it may record structural `[Placeholder]` labels as a **drafting aid**, NOT a privacy control — `case-facts.md` itself holds the mapping and every downstream agent reads it in the conversation:

- **Party identifiers** — Plaintiff / Defendant / Petitioner / Respondent / Authorised Signatory names → `[Plaintiff]`, `[Defendant No. 1]`, `[Authorised-Signatory-1]`
- **Addresses** — Registered office / principal place of business / premises addresses → `[Address-Placeholder]`
- **Government & corporate identifiers** — CIN, PAN, GSTIN → `[CIN-Placeholder]`, `[PAN-Placeholder]`, `[GSTIN-Placeholder]`
- **IP registration & case numbers** — Trade Mark Reg. No., Patent No., Design Reg. No., `CS (COMM)` / `C.O. (Comm.IPD-TM)` / `C.O. (Comm.IPD-PAT)` case numbers → `[TM-Reg-No-Placeholder]`, `[Patent-No.-Placeholder]`, `[Design-Reg-No-Placeholder]`
- **Financial figures** — Damages quantum, annual sales revenue, advertising spend, licensing royalties → `[Damages-Quantum-Placeholder]`
- **Notice & statutory dates** — Cease-and-desist notice dates, first-use / priority / renewal dates → `[Cease-and-Desist-Placeholder]`, `[Date-Placeholder]`

If client confidentiality requires it, remove or mask client identifiers **before** loading documents into a session. As an optional manual step, you can use the separate `pseudonymisation-gateway` repository by hand before passing documents to this connector.

## ⚖️ DPDP Act 2023 — what this means for you

**Publisher position.** wolfgang_rush, in its capacity as software publisher, is **neither a Data Fiduciary nor a Data Processor** under the DPDP Act 2023 in respect of this connector. The MCP server runs on your machine without any wolfgang_rush server, telemetry, or API endpoint that the publisher controls. Section 2(i) requires "determining purpose and means of processing" — wolfgang_rush determines neither.

**User position.** You — the advocate using this connector — are the **Data Fiduciary** for your own client's personal data. This was true before installing the connector and remains true after. Your obligations under Sections 4, 5, 6, 8, 9, 11, 13 of the DPDP Act 2023 continue independent of this connector.

**What the connector helps with.** The Reader's per-document audit log supports Section 8(8) (data accuracy). The Section 17(2)(a) exemption ("personal data processed for the purposes of any legal proceeding") substantially covers most everyday advocate processing. Because this connector does not strip or mask personal data before sending loaded documents to your AI model, you remain responsible for redacting or masking client identifiers beforehand (for instance manually via the separate `pseudonymisation-gateway` repository) where Section 8(5) or client instructions require it.

**What the connector does not do.** It does not pseudonymise data sent to your AI model, and does not, by itself, satisfy any DPDP notice / consent / grievance-redressal obligation. Those remain yours to operationalise. It does not cover Anthropic's or Google's position as the LLM operator — that is governed by your AI provider's own terms.

→ **Full DPDP applicability analysis: [wolfgangrush.github.io/mcpb/dpdp/](https://wolfgangrush.github.io/mcpb/dpdp/)**

## Multilingual install guides

[हिन्दी](https://wolfgangrush.github.io/mcpb/hi/) · [मराठी](https://wolfgangrush.github.io/mcpb/mr/) · [தமிழ்](https://wolfgangrush.github.io/mcpb/ta/) · [తెలుగు](https://wolfgangrush.github.io/mcpb/te/) · [বাংলা](https://wolfgangrush.github.io/mcpb/bn/) · [ગુજરાતી](https://wolfgangrush.github.io/mcpb/gu/) · [ಕನ್ನಡ](https://wolfgangrush.github.io/mcpb/kn/) · [ਪੰਜਾਬੀ](https://wolfgangrush.github.io/mcpb/pa/) · [മലയാളം](https://wolfgangrush.github.io/mcpb/ml/) · [اردو](https://wolfgangrush.github.io/mcpb/ur/)

## ⚠️ AI verification disclaimer · 🔒 Confidentiality notice

> **⚠️ AI can make mistakes — please verify the information before filing.**
> Every draft produced by this connector is a STARTING POINT. The Verifier
> agent runs an anti-hallucination firewall and the Overseer agent runs an
> opposing-counsel review, but neither replaces an advocate's independent
> verification of statutory references, citation accuracy, factual fidelity,
> and Registry-formatting compliance with the user's High Court / forum.
> The advocate filing the pleading remains responsible for the contents.
>
> **🔒 Confidentiality notice.** Case documents you load are sent to the AI
> model you use (Claude or Gemini), and the model sees real names, numbers,
> and figures. The `[Placeholder]` labels in `case-facts.md` are a drafting
> aid, NOT a privacy control, and `save_draft_as_docx` performs no local
> re-substitution. If confidentiality requires it, remove or mask client
> identifiers before loading documents (for example, manually using the
> separate `pseudonymisation-gateway` repository).

## Examples

Three example prompts that demonstrate core functionality. Full prompt text with expected tool sequence is in `SAMPLE-CASES/README.md`.

- *"Draft a trademark-infringement suit under Sections 27 and 29 of the Trade Marks Act 1999."*
- *"Draft a copyright-infringement suit under Section 51 of the Copyright Act 1957."*
- *"Draft a Section 64 patent-revocation petition before the High Court."*

See `SAMPLE-CASES/README.md` for the full prompt text and the expected tool-call sequence the Anthropic reviewer can use to exercise the pipeline end-to-end.

## License

MIT.

## Publisher

**wolfgang_rush** — independent open-source legal-tech publisher. Contact: wolfgangrush@gmail.com

## Source

<https://github.com/Wolfgangrush/indian-ip-drafting-mcpb>

## Sample cases

See `SAMPLE-CASES/`.
