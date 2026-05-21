# Overeni

## Metodické posouzení tvrzení

Tvrzení „Nejlepší způsob jak ziskat exaktní řešení ulohy barvení grafu je použití MIP“ je v nynější podobě příliš obecné na přímé potvrzení nebo vyvrácení.

Největší problém je nejednoznačnost slov „nejlepší“, „exaktní řešení“ a „úloha barvení grafu“. Bez doplnění nelze určit, zda se má hodnotit:

- rychlost nalezení důkazu optimálnosti,
- úspěšnost na třídě instancí,
- škálovatelnost na velké grafy,
- snadnost implementace,
- robustnost solveru,
- nebo kombinace těchto kritérií.

Stejně tak není určené, zda se srovnává MIP s jinými exaktními metodami, například branch-and-bound, CP, SAT, specializovanými algoritmy nebo hybridními přístupy. V některých třídách instancí může MIP vycházet velmi silně, ale z obecného tvrzení nelze odvodit, že je univerzálně „nejlepší“.

## Co by muselo být definováno

Aby šlo tvrzení potvrdit nebo vyvrátit, musí být přesně určeno:

1. Co znamená „nejlepší“ a podle jaké metriky se měří.
2. Jaký přesně problém barvení grafu se řeší, včetně velikosti a vlastností grafů.
3. Co přesně znamená „exaktní řešení“ v tomto kontextu.
4. Jaké metody tvoří srovnávací základnu.
5. Na jakém souboru instancí a v jakém hardwarovém a softwarovém nastavení se porovnává.

## Relevantní typy zdrojů

Pro takové tvrzení jsou relevantní hlavně:

- systematické přehledy a srovnávací studie exaktních metod pro graph coloring,
- benchmarky na standardních sadách instancí,
- články v recenzovaných časopisech nebo konferencích o exact graph coloring,
- studie porovnávající MIP s alternativami na stejných instancích a za stejných podmínek,
- metodické zdroje k solverům a modelům, pokud popisují nastavení a omezení.

Méně vhodné jsou blogy, marketingové texty, neporovnané demonstrační příklady nebo práce bez jasně popsané metodiky.

## Metodická opatrnost

Je třeba hlídat zejména to, aby se:

- nezaměnila korelace s kauzalitou,
- nepřecenila velikost rozdílů mezi metodami,
- nevyvozoval univerzální závěr z omezeného benchmarku,
- neignorovaly případy, kde jiná exact metoda funguje lépe,
- nepracovalo s nejasným nebo přizpůsobeným měřítkem „nejlepší“.

## Klasifikace problému

| Strana | Spravna tvrzeni | Nepodlozena | Zavadejici | Chybna | Argumentacni fauly | Problemy se zdroji |
|---|---:|---:|---:|---:|---:|---:|
| Obhajce | 0 | 0 | 0 | 0 | 0 | 0 |
| Oponent | 0 | 0 | 0 | 0 | 0 | 0 |

Poznámka: v této fázi nebyly dodány žádné argumenty ani podkladové studie, takže věcnou klasifikaci konkrétních tvrzení nelze udělat; posouzení je zatím čistě metodické.

## Závěr

Tvrzení je v této podobě nejednoznačné a bez doplnění metriky, srovnávací základny a typu instancí není plně ověřitelné. Pro potvrzení nebo vyvrácení je nutné opřít se o kvalitní srovnávací literaturu a benchmarky, nikoli o izolované příklady.

