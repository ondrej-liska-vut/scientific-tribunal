# Obhajoba

MIP je v exaktním barvení grafu standardní a velmi silný obecný přístup: modeluje přesně konflikty mezi sousedními vrcholy, dobře se napojuje na branch-and-bound / branch-and-cut a hlavně umí dodat certifikát optimality, tedy důkaz, že nalezené řešení je opravdu minimální.

Výrok „nejlepší způsob“ je ale třeba číst prakticky, ne absolutně. Pro mnoho instancí je MIP jeden z nejlepších univerzálních nástrojů, zejména když chceme nejen najít řešení, ale i formálně prokázat optimalitu. Neplatí však, že by byl vždy nejrychlejší pro každou rodinu grafů; na některých strukturách mohou být účinnější specializované algoritmy nebo constraint programming.

Tato pozice odpovídá běžné odborné literatuře k exaktnímu graph coloring: surveyům, kapitolám o integer programming a pracím na branch-and-cut formulacích.

