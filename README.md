# Elections Scraper 2017

Tretí projekt na Python Akadémii od Engeta.

## Popis projektu

Tento projekt slúži k extrahovaniu výsledkov parlamentných volieb v roku 2017. Odkaz k prehliadnutiu nájdete [tu](https://volby.cz/pls/ps2017nss/ps3?xjazyk=CZ).

## Inštalácia knižníc

Knižnice použité v kóde sú uložené v súbore `requirements.txt`. Pre inštaláciu odporúčam použiť nové virtuálne prostredie a s nainštalovaným manažerom spustiť nasledovne:

    py -m pip install -r requirements.txt

## Spustenie projektu

Spustenie súboru `main.py` v rámci príkazového riadku vyžaduje dva povinné argumenty. Následne sa vám stiahnu výsledky ako súbor s príponou `.csv`.

    py main.py <odkaz-uzemneho-celku> <vysledny-subor>

## Ukážka projektu

Výsledky hlasovania pre okres Benešov:

1. argument: `https://volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2101`
2. argument: `vysledky_benesov.csv`

Spustenie programu:

    py main.py "https://volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2101" "vysledky_benesov.csv"

Priebeh sťahovania:

    STAHUJEM DATA Z VYBRANEHO URL: https://volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2101
    UKLADAM DO SUBORU: vysledky_benesov.csv
    UKONCUJI main

Čiastočný výstup:

    code,location,registered,envelopes,valid,...
    529303,Benešov,13104,8485,8437,...
    532568,Bernartice,191,148,148,...
    ...