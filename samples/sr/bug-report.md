# Ponovljen zahtev za plaćanje kreira drugu fakturu

Konstruisan primer za izmišljeni pretplatnički proizvod. Nalazi, rezultati i dokazi su ilustrativni. Ne sadrže podatke klijenata i ne predstavljaju stvarnu proveru.

BUG-001. Ozbiljnost: visoka. Predlog prioriteta: P1, uz dogovor sa vlasnikom proizvoda. Povezana provera: BILL-03.

## Preduslovi

Sandbox nalog sa mesečnim planom, odobrena test kartica i proxy koji može da odloži prvi odgovor plaćanja. Za ponovni pokušaj koristi se isti ključ zahteva.

## Koraci za reprodukciju

1. Pošaljite jedno plaćanje pretplate sa ključem demo-pay-104.
2. Odložite odgovor dok klijent ne ponudi ponovni pokušaj.
3. Ponovite zahtev sa istim ključem, pa dozvolite završetak oba odgovora.
4. Pregledajte fakture i sintetički zapis sandbox događaja.

## Očekivano

Jedno plaćanje i jedna faktura. Ponovljeni zahtev vraća rezultat prvobitnog zahteva.

## Zabeleženo u ovom primeru

Kreirane su dve fakture, INV-DEMO-104-A i INV-DEMO-104-B, svaka na EUR 29, za isti ključ zahteva. To može dovesti do duple naplate.

## Dokazi

Ilustrativni zapis: zahtev demo-pay-104 → faktura INV-DEMO-104-A; ponovni pokušaj demo-pay-104 → faktura INV-DEMO-104-B. Identifikatori su izmišljeni za ovaj primer.
