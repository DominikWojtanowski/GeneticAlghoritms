# Algorytmy Genetyczne – Dominik Wojtanowski

### Spis treści:
1. [Algorytmy genetyczne - wprowadzenie](#algorytmy-genetyczne---wprowadzenie)
2. [Do czego powinno używać się algorytmów genetycznych](#do-czego-powinno-używać-się-algorytmów-genetycznych)
3. [Wady i zalety](#wady-i-zalety)
    * [Wady](#wady)
    * [Zalety](#zalety)
4. [Sposoby kodowania problemu](#sposoby-kodowania-problemu)
5. [Parametry algorytmów - omówienie](#parametry-algorytmów---omówienie)
    * [Ilość populacji](#ilość-populacji)
    * [Prawdopodobieństwo mutacji](#prawdopodobieństwo-mutacji)
    * [Prawdopodobieństwo krzyżowania](#prawdopodobieństwo-krzyżowania)
    * [Procent elityzmu](#procent-elityzmu)
    * [Ilość generacji](#ilość-generacji)
6. [Wybieranie następnej generacji - sposoby](#wybieranie-następnej-generacji---sposoby)
7. [Krzyżowanie - kilka typów](#krzyżowanie---kilka-typów)
8. [Mutacja - kilka typów](#mutacja---kilka-typów)
9. [Najpopularniejsze parametry początkowe](#najpopularniejsze-parametry-początkowe)

## Algorytmy genetyczne - wprowadzenie
Algorytmy Genetyczne - algorytmy wzorowane na ewolucji Karola Darwina. Głównym celem tych algorytmów nie jest znalezienie w 100% idealnego rozwiązania, ale znalezienie wystarczająco dobrego rozwiązania, które (miejmy nadzieję) znajdzie się bardzo blisko tego globalnego rozwiązania.

## Do czego powinno używać się algorytmów genetycznych
Zacznijmy od tego, że w świecie informatyki nie ma uniwersalnego algorytmu na każdy problem, tak jest i w przypadku algorytmów genetycznych.

Algorytmy Genetyczne królują pod względem elastyczności, jednak płacą za to cenę konieczności dokładnego wybrania parametrów i wymagają większej mocy obliczeniowej.
Istnieją przypadki, w których powinniśmy używać właśnie algorytmów genetycznych, są to:

- Kiedy funkcja, którą optymalizujemy, jest trudna do opisania matematycznie
- Przestrzeń rozwiązania jest wielka i wielomodalna
- Inne metody optymalizacji nie mogą uciec z optimum lokalnego
- Trzeba zoptymalizować wiele założeń
- Kiedy czas obliczeń nie jest aż tak ważny jak szerokość potencjalnych rozwiązań

## Wady i zalety

### Wady

- Zazwyczaj długi czas na znalezienie globalnego optimum
- Znalezienie dobrej konfiguracji potrafi być trudne
- Istnieje ryzyko wpadnięcia do lokalnego optimum, kiedy przestrzeń rozwiązania jest skomplikowana
- Rozwiązania genetycznych algorytmów zazwyczaj nie są idealne, a są w miarę dobrą estymacją rozwiązania

### Zalety

- Jest w stanie przeszukać całą przestrzeń rozwiązania
- Jest dostosowany do wielowątkowości
- Jest elastyczny (da się go stosować do szerokiej gamy problemów)
- Są w pewnym stopniu odporne wobec nieprecyzyjnych danych, szumów w danych
- Da się je stosować w złożonych problemach

## Sposoby kodowania problemu
Dane w świecie da się reprezentować na wiele sposobów, dana jest obecna albo nie jest (binarnie), wartości danych (system dziesiętny), w algorytmach genetycznych nie zauważymy zmian wobec sposobu reprezentacji w świecie.

Omówmy więc sposoby reprezentacji danych w danym problemie:
- binarnie (być albo nie być)
- dziesiętnie (wartości rzeczywiste, faktyczna wartość danych)
- permutacja (kolejność danych)
- drzewo (typowa struktura drzewa)

Każdy z tych sposobów ma swoje wady i zalety, ogólnie nie powinno się stosować jednego sposobu kodowania do każdego typu problemu.

## Parametry algorytmów - omówienie
Zacznijmy od tego, że według "No free lunch theorem" autorstwa Davida Wolperta i Williama Macready'ego nie istnieją najlepsze wartości parametrów, które możemy wybrać, będziemy wybierać więc wartości sprawdzone i wystarczająco dobre.

Warto wiedzieć, jakie faktycznie parametry można i powinno dać się modyfikować w tego typu algorytmach, te parametry to:
- ilość populacji
- prawdopodobieństwo mutacji
- prawdopodobieństwo krzyżowania
- procent elityzmu (ile procent najlepszych rozwiązań przechodzi bez selekcji)
- ilość generacji
- ilość populacji, która przechodzi dalej w ramach selekcji najlepszego spośród k wybranych osobników (bez osobników, które przeszły w ramach elityzmu)

### Ilość populacji
W świecie, gdzie dane nie są ograniczone, ilość populacji powinna być nieskończenie wielka (im więcej, tym lepiej), niestety my w takim świecie nie żyjemy, więc musimy wybrać wystarczająco dobrą ilość populacji (nie ma jednej najlepszej).

Istnieje kilka standardów wybierania ilości populacji:
- 10 * wymiar_problemu (2d, 3d itd.) 
- liczba_zmiennych_jednego_osobnika^2
- liczba populacji w okolicach 50 - 200

Przy wybieraniu odpowiedniej ilości osobników trzeba myśleć o wymaganych zasobach na generacje z taką ilością osobników.

### Prawdopodobieństwo mutacji
Podobnie jak w naturze potrzebna jest mutacja do przetrwania i rozwijania się gatunków, tak i w algorytmie genetycznym jej potrzebujemy. Ponownie jak w prawdziwym świecie zbyt mała mutacja doprowadza do prawie identycznego gatunku, a zbyt duża doprowadza do zbyt różnego gatunku. W algorytmach genetycznych zbyt mała mutacja prowadzi do optimum lokalnego, tak zbyt duża doprowadzi do losowego szukania.

Istnieje możliwość dynamicznego zmniejszania prawdopodobieństwa mutacji i podobnych, jednakże ta możliwość nie będzie omawiana w mojej prezentacji.
Złote standardy do określenia prawdopodobieństwa mutacji:
- 1/liczba_zmiennych_jednego_osobnika (statystycznie jeden gen zostanie zmieniony)
- 1% do 5% (0.01 - 0.05)
lub nawet jeszcze mniejsze typu (0.01% -> 0.001)

### Prawdopodobieństwo krzyżowania
Aby przetrwać, zwierzęta potrafią się rozmnażać w jednym gatunku i w taki sposób krzyżować swoje geny, z tej idei skorzystamy również w naszym algorytmie. Dlatego również nie możemy dać krzyżowania wartości 100%, bo wtedy nawet rozwiązania najbardziej optymalne, nie licząc tych elitarnych, ucierpią, a tak to jest możliwość (większa lub mniejsza), że jednak te jedne z najlepszych rozwiązań nie ucierpią.

Złote standardy do określenia krzyżowania:
- 60% (Kenneth De Jong) 
- 90% (Grefenstette) 
- 50% (David L. Carroll)

Wiadomo, że jednak stałe parametry nijak się mają do faktycznej dynamicznej aktualizacji parametrów, jednak w tej prezentacji nie będę omawiał dynamicznie zmienianych parametrów.

### Procent elityzmu
Natura rządzi się swoimi prawami, a jednym z nich jest prawo dżungli, przetrwają najsilniejsi, a los słabszych jednostek jest niepewny. Jak wcześniej przedstawiłem, algorytmy genetyczne w swoim założeniu korzystają w nadmiarze z założeń ewolucji Darwina.

Przedstawmy więc złoty standard co do procentu elityzmu:
- od 1% do 5% populacji

Nie bierzemy 0% procent elityzmu, ponieważ wtedy możemy zmienić najlepsze rozwiązanie i doprowadzić do regresu zamiast progresu.
Nie bierzemy mniejszych ilości, ponieważ wtedy w zbyt wolnym stopniu będziemy się zbliżać do rozwiązania, a większych ilości, ponieważ wtedy różnorodność w pewnym momencie po prostu przestanie obowiązywać i nie dojdziemy do lepszego rozwiązania.

### Ilość generacji
Zwierzęta dostosowując się do warunków środowiska poprzez ewolucję nie robią tego natychmiastowo, następuje to przez wiele pokoleń, aż zmiany będą na tyle wielkie, że nastąpi dostosowanie się do środowiska. Genetyczne algorytmy również nie działają poprzez 1 pokolenie (generację), tylko zajmują swój czas.

Przedstawmy więc złoty standard co do ilości generacji:
- 1000 (K. De Jong)
- 100 (David L. Carroll)

## Wybieranie następnej generacji - sposoby

1. Wybieranie poprzez losowanie kołem z jednym stałym punktem
2. Wybieranie poprzez losowanie kołem z kilkoma stałymi punktami
3. Wybieranie poprzez turniej

Każdy z tych sposobów nie dotyczy absolutnie najlepszych rozwiązań w danym momencie, ponieważ one przechodzą dalej w ramach elityzmu.

## Krzyżowanie - kilka typów

1. Krzyżowanie poprzez losowanie jednego punktu i przepisywanie genów z jednego rodzica do tego punktu i następnego rodzica po tym punkcie
2. Krzyżowanie poprzez wybranie dwóch punktów i utworzenie przedziału, do pierwszego punktu przepisujemy od drugiego rodzica, później od pierwszego do drugiego punktu przepisujemy z rodzica pierwszego, później znowu od rodzica drugiego.
3. Krzyżowanie poprzez wybranie dwóch punktów i utworzenie przedziału, najpierw przepisujemy od pierwszego do drugiego punktu na odpowiednich indeksach, później z puli punktów do wpisania z drugiego rodzica usuwamy te, które zostały przepisane z pierwszego rodzica, i cyklicznie od pierwotnej pozycji po 2 punkcie z rodzica przepisujemy cyklicznie geny aż do wypełnienia dziecka kompletnie.
4. Krzyżowanie poprzez losowanie dla każdego genu osobno z którego rodzica go wpiszemy.

## Mutacja - kilka typów

1. Mutacja poprzez zanegowanie jednego bitu na losowej pozycji (wymaga kodowania binarnego osobnika)
2. Mutacja poprzez zamienienie dwóch genów w jednym osobniku miejscami
3. Mutacja poprzez odwrócenie przedziału genów określanego przez dwa punkty w jednym osobniku
4. Mutacja poprzez przetasowanie położenia genów w wylosowanym poprzez dwa punkty przedziale
5. Mutacja poprzez zmienienie wartości genu osobnika na losowy na losowej pozycji

## Najpopularniejsze parametry początkowe

Zacznijmy od tego, że dynamiczne dostosowywanie parametrów króluje, niestety zagłębienie go pozostawiam dla chętnych. Przed dynamicznym podejściem ujawiły się następujące "optymalne" wartości parametrów, które zostały przetestowane przez naukowców i rynek.

#### Kenneth De Jong

* Wielkość populacji: 50
* Ilość generacji: 1000
* Typ krzyżowania: dwupunktowy
* Prawdopodobieństwo krzyżowania: 0.6
* Typ mutacji: negacja bitu
* Prawdopodobieństwo mutacji: 0.001

Te parametry dobrze działają dla optymalizacji funkcji.

#### Edward Grefenstette

* Wielkość populacji: 30
* Typ krzyżowania: dwupunktowy
* Prawdopodobieństwo krzyżowania: 0.9
* Typ mutacji: negacja bitu
* Prawdopodobieństwo mutacji: 0.01

Sprawdza się dla funkcji wymagających sporych obliczeń.

#### David L. Carroll

* Wielkość populacji: 5
* Ilość generacji: 100
* Typ krzyżowania: równomierny
* Prawdopodobieństwo krzyżowania: 50%
* Typ mutacji: skok i dopieszczanie (negacja najwięcej znaczących bitów, negacja najmniej znaczących bitów)
* Prawdopodobieństwo mutacji: 0.02 i 0.04 

Przy tych danych następuje wiele restartów, przy których jest zachowywane najlepsze rozwiązanie z poprzedniego wywołania. To na tyle, jeśli chodzi o prezentację.rzy tych danych następuje wiele restartów przy którym jest zachowywane najlepsze rozwiązanie poprzedniego wywolania
