---
name: "arxiv-paper-retriever"
description: "Use when the user wants to find, inspect, summarize, or download a paper from arXiv. Trigger on arXiv IDs, arxiv.org URLs, paper titles, DOI-based lookup, metadata requests, abstract requests, PDF links, latest versions, or full-paper summaries."
---

# arXiv Paper Retriever

## Postup

1. Identifikuj článek podle arXiv ID, URL, názvu nebo DOI.
2. Nejprve použij MCP server/tool s názvem `arxiv`; nepoužívej přímé webové URL na arxiv.org, pokud MCP server funguje.
3. Preferuj nejnovější arXiv verzi, pokud uživatel nechce konkrétní verzi.
4. Rozlišuj mezi shrnutím abstraktu a shrnutím celého článku.
5. Pokud článek není na arXiv, řekni to a zkus jiný spolehlivý zdroj.

## Výstup

- Název
- Autoři
- arXiv ID
- Datum/verze
- Abstrakt nebo shrnutí
- PDF odkaz
- Poznámka k dostupnosti

## Pravidla

- Ověř arXiv ID a URL.
- Nevymýšlej metadata ani tvrzení z článku.
- Neshrnuj celý článek, pokud nebyl skutečně přečten.