# Haaratsi töö simulaator

## Programmi lühikirjeldus

Programmeerimise aluste projektitööna valmis haaratsi töö simulaator.

Programmi käivitamisel kuvatakse kasutajale menüü võimalike töörežiimidega. Kasutaja valib soovitud tegevuse ning programm simuleerib selle täitmist.

## Programmi ülesehitus

Programm järgib lihtsustatud mikrokontrolleri programmi ülesehituse põhimõtteid.

### 1. Süsteemi parameetrid

Selles osas määratakse süsteemi reeglid ja füüsilised ühendused.

### 2. Süsteemi juhtimisfunktsioonid

Siia kuuluvad haaratsi juhtimiseks vajalikud funktsioonid, sealhulgas mootori töö juhtimine ja surveanduri töö simuleerimine.

### 3. Süsteemi juhtimine

Selles osas käivitatakse juhtimisfunktsioonid ja määratakse programmi juhtimisloogika.

## Programmi loogika

Programmi käivitamisel kuvatakse kasutajale haaratsi juhtmenüü:

1. Haara detail, kuni saavutatakse määratud surve
2. Ava haarats kuni lõpulülitini
3. Kontrolli andurite diagnostikaolekut
4. Välju programmist

### Haaratsi sulgemine

Kui kasutaja valib menüüst **1**, küsib programm, millise surveni haarats sulgeda. Sisestada saab täisarvu vahemikus **10–100**.

Programm kontrollib, kas sisestatud väärtus jääb lubatud vahemikku. Kui väärtus ei sobi, palub programm kasutajal sisendit parandada. Kehtiva sisendi korral simuleeritakse haaratsi sulgumist.

Survet simuleerib funktsioon `simulate_pressure`, mis tagastab täisarvulise väärtuse vahemikus **10–100**.

Mootori tööd simuleerib funktsioon `run_motor`. Selle parameetrid määravad, kas mootor on lubatud, millises suunas see liigub ja millise kiirusega töötab.

Kui haarats on sulgunud, teatab programm kasutajale, et käsk on täidetud.

### Haaratsi avamine

Kui kasutaja valib menüüst **2**, avatakse haarats uuesti kuni lõpulülitini.

Enne sulgemist ja avamist kontrollib programm haaratsi hetkeseisu. Kui haarats on juba suletud, ei saa seda uuesti sulgeda. Kui haarats on juba avatud, ei saa seda uuesti avada.

### Andurite diagnostika

Menüüvalikuga **3** kontrollib programm andurite diagnostikaolekut.

### Programmist väljumine

Menüüvalikuga **4** väljub kasutaja programmist. Selleks kasutatakse funktsiooni `sys.exit()`.