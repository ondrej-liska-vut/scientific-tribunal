---
name: "arxiv-paper-downloader"
description: "Použij, když uživatel chce stáhnout článek z arXiv jako skutečný PDF soubor do složky projektu nebo workspace. Spusť při požadavcích jako stáhni článek, ulož PDF, dej článek do ./papers, nebo najdi a stáhni arXiv článek podle ID, názvu nebo URL. Nejprve používej pouze arXiv MCP nástroje, zejména `mcp_arxiv_search_papers` a `mcp_arxiv_download_paper`; nepoužívej curl, PowerShell, wget, browser fetch ani ruční scrapování arxiv.org, pokud to uživatel výslovně nepovolí jako fallback."
---

# arXiv Paper Downloader

## Účel

Stáhnout článek z arXiv jako skutečný PDF soubor do složky.

Tento skill slouží pro stahování a ukládání článků.  
Pro shrnutí nebo analýzu článků použij samostatný workflow pro čtení nebo sumarizaci článků.

## Pravidla pro nástroje

- Vždy nejprve používej arXiv MCP nástroje.
- Pokud uživatel zadá název, téma nebo částečný dotaz, použij `mcp_arxiv_search_papers`.
- Pokud je známé arXiv ID, použij `mcp_arxiv_download_paper`.
- `mcp_arxiv_read_paper` použij pouze tehdy, když uživatel chce článek zkontrolovat, přečíst nebo ověřit jeho obsah.
- Nepoužívej PowerShell, terminálové příkazy, curl, wget, Invoke-WebRequest, browser fetch ani ruční scrapování arxiv.org.
- Pokud MCP nástroj není dostupný nebo selže, zastav se a oznam chybu.
- Fallback metody použij pouze po výslovném souhlasu uživatele.

## Postup

1. Identifikuj cílový článek podle:
   - arXiv ID, např. `2506.21828`
   - arXiv URL
   - názvu článku
   - vyhledávacího dotazu

2. Pokud není známé arXiv ID:
   - zavolej `mcp_arxiv_search_papers`
   - vyber nejlepší shodu
   - ptej se pouze tehdy, pokud je více výsledků nejednoznačných

3. Stáhni článek:
   - zavolej `mcp_arxiv_download_paper`
   - zkontroluj, zda výsledek obsahuje lokální cestu k PDF souboru

4. Ulož článek do workspace:
   - pokud výsledek MCP obsahuje lokální cestu k PDF, zkopíruj tento PDF soubor do požadované složky
   - výchozí složka je `./papers/`
   - pokud složka neexistuje, vytvoř ji
   - použij čitelný název souboru, ideálně:
     `arxiv-<id>-<kratky-nazev>.pdf`

5. Oznam výsledek:
   - arXiv ID
   - název článku
   - finální cesta k souboru ve workspace
   - zda byl PDF soubor skutečně fyzicky uložen

## Důležitá pravidla

- Netvrď, že PDF je ve workspace, pokud nebyla ověřena jeho cesta.
- Jasně rozlišuj mezi:
  - článkem staženým do lokální kolekce/cache MCP serveru
  - PDF souborem fyzicky zkopírovaným do složky projektu
- Pokud MCP download uloží článek pouze do interní kolekce a nevrátí cestu v souborovém systému, jasně to řekni.
- Nevymýšlej si lokální cesty.
- Neshrnuj článek, pokud o to uživatel výslovně nepožádá.