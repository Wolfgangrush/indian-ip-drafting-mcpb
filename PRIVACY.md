# Privacy Policy

This connector follows the canonical wolfgang_rush privacy policy.

**Full text:** <https://wolfgangrush.github.io/privacy/>

## Summary

- **Data collected:** none
- **Server operated by Publisher:** none
- **Telemetry / analytics:** none
- **Third-party sharing:** none
- **Data retention:** none

The MCP server runs locally on the user's machine and the Publisher (wolfgang_rush) never receives any user data. However, the case documents you load are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures.

## Claude memory · chat history · uploaded files

This connector does **not** read, query, or extract data from Claude memory, chat history, conversation summaries, or user-uploaded files unless explicitly passed to it. It operates **only** on files the user explicitly places in the case-folder argument passed to its tools (`read_case_folder(path)` and equivalents).

## Privacy and placeholders

This connector does **not** run a pseudonymisation gateway, a three-layer privacy firewall, or automated local re-substitution. Case documents you load are sent to the AI model you use (Claude or Gemini), which sees real names, numbers, and figures. Any `[Placeholder]` labels recorded in `case-facts.md` are a drafting aid, **not** a privacy control.

If client confidentiality requires it, remove or mask client identifiers before loading documents into a session — for example, by using the separate `pseudonymisation-gateway` repository by hand as an optional manual step.

## Contact

wolfgangrush@gmail.com
