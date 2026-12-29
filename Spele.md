# Spēles dokumentācija: «Kauliņu cīņa līdz 25»

## 1. Spēles apraksts
Spēle **«Kauliņu cīņa līdz 25»** ir vienkārša gājienu datorspēle vienam spēlētājam (vai pārmaiņus diviem spēlētājiem), kuras mērķis ir pirmajam sasniegt vai pārsniegt **25 punktus**.

Katrā gājienā spēlētājs met seššķautņu metamo kauliņu (`1–6`):
* Ja uzkrīt skaitlis no **2 līdz 6**, šī vērtība tiek pieskaitīta **gājiena (nenostiprinātajiem) punktiem**, un spēlētājs var izvēlēties: mest kauliņu vēlreiz, lai palielinātu gājiena summu, vai **«Saglabāt punktus»**, lai beigtu gājienu un pārskaitītu gājiena punktus uz kopējo rezultātu.
* Ja uzkrīt **1**, spēlētājs zaudē visus šī gājiena nenostiprinātos punktus (kopējie jau saglabātie punkti nemainās), un gājiens beidzas.
* Spēle beidzas, tiklīdz kopējais punktu skaits sasniedz vai pārsniedz **25 punktus** — tiek parādīts paziņojums par uzvaru un gājienu skaits, kurā mērķis sasniegts.

---

## 2. Prasību specifikācija

### Funkcionālās prasības
* Spēles sākumā kopējie punkti ir `0`, gājiena punkti ir `0`, gājiena numurs ir `1`.
* Lietotājs var nospiest pogu **«Mest kauliņu»**, lai nejauši iegūtu skaitli no `1` līdz `6`.
* Ja izkrīt `1`: gājiena punkti kļūst `0`, tiek parādīts paziņojums par gājiena beigu neveiksmi, un sākas nākamais gājiens.
* Ja izkrīt `2–6`: izkritusī vērtība tiek pieskaitīta gājiena punktiem, un lietotājam ir pieejamas darbības **«Mest kauliņu»** (vēlreiz) un **«Saglabāt punktus»**.
* Nospiežot **«Saglabāt punktus»**: gājiena punkti tiek pieskaitīti kopējiem punktiem, gājiena punkti tiek atiestatīti uz `0`, un sākas nākamais gājiens.
* Kad `kopējie_punkti >= 25`, tiek parādīts beigu paziņojums ar rezultātu un poga **«Jauna spēle»**.

### Nefunkcionālās prasības
* Skaidrs, pārskatāms grafiskais interfeiss latviešu valodā ar labi salasāmiem uzrakstiem un pogām.
* Stabils darbs bez kļūmēm, ja spēlētājs atkārtoti sāk jaunu spēli.
* Vienkārša, uzturama koda struktūra, kur atsevišķi atdalīta kauliņa mešanas un punktu aprēķina loģika.

---

## 3. Struktūrskice

```text
+-------------------------------------------------------+
|              SPĒLE: KAULIŅU CĪŅA LĪDZ 25              |
+-------------------------------------------------------+
| Kopējie punkti: [ 0 / 25 ]     Gājiens Nr.: [ 1 ]     |
| Gājiena (nenostiprinātie) punkti: [ 0 ]               |
+-------------------------------------------------------+
|                  [ METAMAIS KAULIŅŠ ]                 |
|                      (skaitlis 1..6)                  |
|                                                       |
|   Paziņojums / statuss (piem., "Izkrita 4. Vari mest  |
|   vēlreiz vai saglabāt punktus.")                     |
+-------------------------------------------------------+
|   [ Mest kauliņu ]   [ Saglabāt punktus ]   [ Jauna ] |
+-------------------------------------------------------+
```

**Loģikas pārejas:**
```text
[Sākums] --(Mest kauliņu)--> [Izkrīt 1..6]
  |-- ja 1 -----> [Gājiena punkti = 0; Gājiens +1]
  |-- ja 2..6 --> [Gājiena punkti += skaitlis]
                     |-- (Saglabāt) --> [Kopējie += Gājiena; Gājiena = 0; Gājiens +1]
                     |-- (Mest vēlreiz) -> [Atpakaļ uz mešanu]
[Kopējie >= 25] -> [Uzvaras paziņojums] --(Jauna spēle)--> [Sākums]
```

---

## 4. Testpiemēru kopa 

| ID | Testa nosaukums | Ievaddati / Darbība | Sagaidāmais rezultāts |
| :--- | :--- | :--- | :--- |
| **TC-01** | Spēles sākuma stāvoklis | Atvērt spēli / nospiest «Jauna spēle» | Kopējie punkti = `0`, gājiena punkti = `0`, gājiena Nr. = `1`, poga «Mest kauliņu» aktīva |
| **TC-02** | Veiksmīgs metiens (2–6) | Nospiest «Mest kauliņu», kad gadījuma skaitlis ir `4` | Gājiena punkti palielinās par `4`, redzama izkritusī vērtība, var mest vēlreiz vai saglabāt punktus |
| **TC-03** | Neveiksmīgs metiens (1) | Gājiena punkti = `8`, nospiest «Mest kauliņu», izkrīt `1` | Gājiena punkti kļūst `0`, kopējie punkti nemainās, gājiena numurs palielinās par `1` |
| **TC-04** | Punktu saglabāšana | Gājiena punkti = `7`, kopējie = `10`, nospiest «Saglabāt punktus» | Kopējie punkti kļūst `17`, gājiena punkti = `0`, gājiena numurs palielinās par `1` |
| **TC-05** | Uzvaras nosacījums (>= 25) | Kopējie punkti = `21`, saglabā gājiena punktus `5` | Kopējie punkti kļūst `26` (`>= 25`), parādās uzvaras paziņojums un poga «Jauna spēle» |
| **TC-06** | Atkārtota spēle | Pēc uzvaras nospiest «Jauna spēle» | Visi skaitītāji atiestatās uz sākuma vērtībām (`0`, `0`, gājiens `1`), spēle turpinās no sākuma |
