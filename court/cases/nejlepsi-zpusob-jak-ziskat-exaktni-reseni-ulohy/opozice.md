# Opozice

[Oponent] Tvrzení je příliš silné. MIP je důležitý a často velmi účinný exaktní přístup, ale nelze ho poctivě označit za „nejlepší“ obecně pro všechny instance barvení grafu.

[Oponent] U velkých nebo strukturálně složitých instancí naráží čisté MIP modely na slabší LP relaxace, velký počet symetrií a vysoké paměťové i časové nároky. V praxi proto často rozhoduje specializace nad obecným MIP: branch-and-cut s problémově specifickými řezy, branch-and-price, SAT/CSP formulace nebo hybridní metody, které kombinují přesné vyhledávání s redukcemi a heuristikami.

[Oponent] Navíc existují celé třídy grafů, kde jsou vhodnější jiné exaktní postupy nebo dokonce přímá polynomiální řešení, takže „nejlepší“ vždy závisí na konkrétní instanci, solveru, dostupné paměti a cíli výpočtu. MIP je tedy jedna silná volba, ne univerzální vítěz.

[Oponent] Přehledové práce o vertex coloring a specializované články k branch-and-cut i CP/SAT přístupům ukazují, že pole exaktních metod je širší než samotné MIP a že výkon je silně kontextový.

