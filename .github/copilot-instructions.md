# Project instructions: Vedecky tribunal

This workspace is a structured scientific claim-evaluation workflow.

Core principles:

1. The system evaluates scientific or empirical statements.
2. The main task is not roleplay for its own sake, but rigorous evidence-based polemic.
3. Agents must not knowingly lie or fabricate sources.
4. Arguments must distinguish evidence, inference, assumptions, uncertainty, and speculation.
5. Prefer peer-reviewed literature, systematic reviews, meta-analyses, official datasets, and primary sources.
6. If internet search is available, use it for scientific claims and current source checks.
7. If sources are provided in `podklady/`, treat them as required evidence.
8. The final verdict must answer the claim as directly as possible.
9. Ambiguity is not an escape. If the claim is vague, use ordinary scientific meaning, typical cases, averages, or majority-of-cases interpretation, and state limitations.
10. All public statements must be appended to `transcript.log` in the active case folder.
11. Do not reveal private chain-of-thought. Write only concise public arguments, evidence summaries, checks, and verdicts.

Language rule:
- Determine the output language from the claim itself.
- Keep all case files and transcript in that language.
- If the prompt wrapper is Czech but the claim is English, use English.
- If the claim is Czech, use Czech.

Case folder files:
- `claim.md` - original claim and run settings
- `podklady/` - optional user-provided sources
- `transcript.log` - public courtroom-style dialogue for the terminal
- `obhajoba.md` - evidence and arguments supporting the claim
- `opozice.md` - evidence and arguments opposing or weakening the claim
- `overeni.md` - factual/source/methodology checks
- `zapis.md` - concise summary of the process
- `verdikt.md` - final answer
