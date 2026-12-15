# Sniego testai

Testai tikrina programos logiką be Windows: Windows API pakeičiamas netikru (`unittest.mock`), todėl jie veikia ir Linux.

```
python tests/paleisti_testus.py            # visi *_testas.py su ../Sniegas.pyw
python tests/paleisti_testus.py --dumai    # + dūmų bandymai, invariantai, pikseliai, sluoksniai (~10 min.)
python tests/vertimu_testas.py Sniegas.pyw # vienas testas
python tests/paleisti_testus.py --gijos 4 --zurnalas rez.txt  # 4 lygiagrečiai, išvestis ir į UTF-8 bylą
```

Reikia Python 3.12 ar naujesnio su tkinter. `ivedimo_testas.py` ir dūmų bandymams reikia tikro lango (Linux – Xvfb, pvz. `Xvfb :99 &` ir `DISPLAY=:99`).

## Aplankai

- `*_testas.py` – testai. Kiekvienas gauna programos bylą kaip pirmą argumentą ir pabaigoje parašo `praėjo/iš viso`.
- `dumu/` – dūmų bandymas: `paleisti.py Sniegas.pyw` paleidžia visą programą su netikru Windows API (`dumas.py` dar tikrina GDI objektų nutekėjimą ir kopijavimą už paveikslėlio ribų), `scenarijus.py` – atsitiktiniai veiksmai. Aplinkos kintamieji: `SEKLA`, `KADRU`, `DAZNIS`, `GYVAS=1` (daug senių, valytuvų, bumbuliukų, langų; įjungtas ledas, jis susidaro po `LEDO_LAIKAS` s – numatyta 2), `KAUP` (sniego kaupimosi greitis), `RITMAS=60` (netikras ekrano ritmas – vykdomas sinchronizuotas kadrų planavimas). Dūmų bandymas krenta ir dėl sugadintos būsenos (NaN, neigiamas aukštis), GDI klaidų (taip pat dvigubo trynimo) ir tikro GDI / `tk_after` nutekėjimo; `CreateDIBSection` ir GDI+ grąžina tikrus buferius ir rankenas, todėl vykdomos ir glotnios snaigės.
- `elgsenos_testas.py` + `dumu/elgsena.py` – elgsenos bandymai su visa programa (reikia Xvfb): siaura lango vieta, per aukštai pakeltas langas, langas prie ekrano viršaus, daug objektų, „Išdėlioti iš naujo“, didelio senio šuolis nuo lango. Tikrinama ir **elgsenos sargais** (`Sniegas.sargu_zingsnis`: blaškosi, krenta vis į tą pačią vietą, krenta be galo, už ekrano, užstrigo, bumbuliukas be vietos) – nė vienas neturi suveikti; sargų savitikra dirbtinai sukelia kiekvieną klaidą. Kitas scenarijus dūmų bandymui – aplinkos kintamasis `SCENARIJUS`.
- `gylio_testas.py` + `dumu/gylis.py` – **gylio** bandymas (reikia Xvfb): atsitiktinės scenos su 3–4 langais vienas virš kito, seniais, valytuvais, bumbuliukais, konfeti, gabalais, purslais, gumulais ir šukėmis. Kiekviename kadre užfiksuojama piešimo tvarka ir tikrinama viena taisyklė: kas toliau (aukštesnio lango gylyje), nenupieštas ant to, kas arčiau, jei persidengia. Gylio „tiesa“ nustatoma nepriklausomai nuo programos žymų (pagal paviršių ir dalelės kilmę); dviprasmiškais atvejais – pagal programos žymą. Dalelėms, kurios gimsta prie daikto ar lango (verstuvo pudra ir perviršis, riedantys grumsteliai, ore atsirandančio daikto pūstelėjimas), kilmė pagal kaimynus nespėliojama. `dumu/gylis_uzdarymas.py` – atkuria uždaryto lango krentančių dalelių gylio atvejį (14.34).
- `saveikos_testas.py` + `dumu/saveikos.py` – sąveikų bandymai (reikia Xvfb, nuo 13.04): nukritęs senis pašokdina šalia gulintį bumbuliuką; gumulas ant senio galvos (vaikštantis susiūbuoja, „Tik stovi vietoje“ – daugiau sniego ir „apči“, to paties ar tolimesnio lango gumulas nepataiko); pustymas nuo langų (dulkės – lango gylyje); kylantis srautas gūsio priekyje (ir jo nėra, kai vėjas pereina per 0); sniegas ant eglių prisninga pakopomis, nupučiamas, perdėliojus išlieka, nuvalius – nuvalomas; spalvoti blizgesiai prie lempučių; tolimų glotnių snaigių permatomumas; išeinantis senis, įjungus „Tik stovi vietoje“, grįžta į ekraną; nuo 13.05 – eglių įvairovė, konfeti atsisukimas, vertikaliai išdėstyti monitoriai, skilties ↺ su susietomis ribomis, nustatymai su nuliniais sąrašais, dėklas našumo testo metu, tempiamas tuščias langas; nuo 13.06 – nebaigtas rinkti laukelio tekstas, „Išjungti“ testo metu, klaida testo etape, žurnalo rotacija, valytuvas ant siauro lango; nuo 13.07 – nutraukto našumo testo laikmatis, automatinio paleidimo nukreipimas pagal versiją ir datą, dešimtainis kablelis ataskaitoje.
- `audito3_testas.py` + `dumu/audito3.py` (13.13), `audito4_testas.py` + `dumu/audito4.py` (13.14–13.20), `audito5_testas.py` + `dumu/audito5.py` (13.21–13.35) – auditų pataisų bandymai (reikia Xvfb).
- `miego_testas.py` + `dumu/miegas.py` (13.36) – stovintis senis užsnūsta ir pabunda (reikia Xvfb).
- `blizgesiu_testas.py` + `dumu/blizg.py` (13.38) – apačios kibirkštėlė užgęsta, kai ją užstumia valytuvo krūva ar nuvalomas sniegas po ja (reikia Xvfb).
- `dumu/invariantai.py` (13.37) – šuolių ir „pasenusios būsenos“ ieškiklis dūmų bandymui: `GYVAS=1 SEKLA=n SCENARIJUS=tests/dumu/invariantai.py paleisti.py Sniegas.pyw`; matuoja simuliacijos laikrodžiais. `dumu/scenarijus_dt.py` – tas pats su kitu kadro žingsniu (`DT`, pvz. 1/240 ar 1/15) ir monitoriais neigiamose koordinatėse.
- `laiko_testas.py` (13.41, papildyta 13.47) – tikras `_kadras()` su netikru ekrano ritmu: dt pagal ekrano atnaujinimus, pavėlavus / pabudus anksčiau, judėjimo suma, tolygumo diagnostika, be ritmo.
- `--dumai` dar paleidžia `dumu/invariantai.py` (sėkla 4, 120 Hz), `dumu/pikseliai.py` (dalinis statinio perpiešimas = pilnas taškas į tašką, reikia Pillow) ir `dumu/dengimas.py` (kas paskutinis nupiešė kiekvieną tašką – niekas nesimato pro kelio sniegą).
- `alfa_testas.py` + `dumu/alfa.py` (13.53, iš „Gemini“ testų) – `AlfaSniegas` (glotnios snaigės): įjungimas/išjungimas be GDI/DIB/GDI+ nutekėjimų, aštrumas, dydis, kaukė.
- `dydziu_testas.py` (13.51) – senių ir valytuvų dydžio padėtys 1–5 (2-oji = buvęs 100 %), senų % perkėlimas, vienodo pločio akys.
- `_pagalba.py` – bendras programos užkrovimas su netikru Windows API naujiems testams (`uzkrauti`, `Tikrintojas`, `baze`).
- `--gijos N` – *_testas.py lygiagrečiai (numatyta 1: viename Xvfb lygiagretūs Tk testai vienas kitam trukdo).
- `irankiai/` – vertimų .po bylos (`po_eksportas.py`, `po_en.py`, `po_pritaikymas.py`) ir nustatymų lango nuotrauka (`visas_langas.py`).

### 13.85: testai, žiūrintys ten, kur klysta naudotojo akis

- `perziuru_testas.py` + `dumu/perziuros.py` (Xvfb) – nustatymų lango peržiūros: kiekviena judanti peržiūra
  perpiešiama ≥ 25 k./s; senis ir valytuvas juda vienodais žingsniais; į kairę žiūrintis senis – tikslus veidrodinis
  atvaizdas; visų peržiūrų užrašai vieno šrifto, spalvos ir atstumo nuo krašto, kintantis vėjo užrašas nešokinėja;
  bumbuliukų ženkliukų langelis ≥ 2 px. Su 13.76–13.84 kiekvienas patikrinimas pagauna bent vieną tą dieną rastą klaidą.
- `patarimo_testas.py` – „Windows 11“ užduočių juostos patarimas po atvertu „File Explorer“ langu keliamas virš sniego.
- `irankiai/zurnalo_tikrintuvas.py sniegas_diagnostika.log [Sniegas.pyw]` – perskaito naudotojo diagnostikos žurnalą
  ir praneša, kas tikrame „Windows“ buvo blogai (patarimai po sniegu, ilgi stabtelėjimai su priežastimi, klaidos,
  GDI / USER nuotėkis, mažai kadrų, DWM). `zurnalo_testas.py` – jo taisyklių bandymai.

