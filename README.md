# Vedecky tribunal

Minimalni workflow pro overovani vedeckych tvrzeni ve VS Code pomoci GitHub Copilot custom agentu.

Cil:
- polozit tvrzeni,
- pripadne pridat zdroje do slozky `podklady/`,
- nechat dva agenty vest poctivou vedeckou polemiku,
- ziskat zive cteny verejny prubeh v konzoli pres `transcript.log`,
- dostat zaver s mirou podpory, kvalitou zdroju a hlavni nejistotou.

## Rychly start

1. Otevri tuto slozku jako root workspace ve VS Code.
2. Spust terminal:

```bash
python tools/watch_court.py
```

3. V Copilot Chatu pouzij prompt:

```text
@overit-tvrzeni Pravidelny spanek zlepsuje schopnost uceni.
```

Nebo pro existujici pripad:

```text
@overit-tvrzeni spanek-a-uceni
```

Vystup by mel prubezne bezet v terminalu a ukladat se do `court/cases/<case>/transcript.log`.

## Pridani podkladu

Do pripadu pridej soubory do:

```text
court/cases/<case>/podklady/
```

Priklady:
- `clanek.md`
- `studie.pdf` (pokud ho Copilot ve VS Code umi precist; jinak pridej textovy vytah)
- `poznamky.md`
- `abstracty.md`

Potom spust:

```text
@overit-tvrzeni <case>
```

## Hlavni role

- `VedeckySoudce` - ridi polemiku a rozhoduje.
- `Obhajce` - hleda nejsilnejsi poctive argumenty, ze tvrzeni plati.
- `Oponent` - hleda nejsilnejsi poctive argumenty, ze tvrzeni neplati nebo neni prokazane.
- `Overovatel` - kontroluje zdroje, tvrzeni, citace, metodologii a fauly.
- `Zapisovatel` - udrzuje strucny verejny zapis a konzolovy transcript.

## Jazyk

Jazyk vystupu se zamkne podle jazyka samotneho tvrzeni. Kdyz je tvrzeni cesky, vsechny vystupy maji byt cesky. Kdyz je tvrzeni anglicky, vsechny vystupy maji byt anglicky.
