<img width="2560" height="1440" alt="explorer_oDvOJRMBtX" src="https://github.com/user-attachments/assets/62c3469d-508f-4a3a-b0fb-e992bf57d094" />

# Sniegas

Sniegas paverčia Windows darbalaukį žiema: snaigės krenta virš langų, kaupiasi ant jų ir ekrano apačioje.

- Snaigės krenta ir svyruoja: jų 15 rūšių – nuo taškelių iki šakotųjų žvaigždžių ir plonų adatėlių. Jas neša vėjas, gūsiai ir sūkuriai.
- Galima įjungti glotnų snaigių judėjimą: kraštai glotnūs, snaigės juda tolygiai, ne taškas po taško (labiau apkrauna kompiuterį).
- Sniegas kaupiasi ekrano apačioje (virš užduočių juostos) ir ant atidarytų langų viršaus. Nutūpusios snaigės pamažu nugrimzta į sniegą.
- Apačioje stovi *pixel art* eglutės su mirksinčiomis lemputėmis; ant jų šakų prisninga.
- Vėjas pusto sniegą nuo langų ir pusnių, ant langų susidaro ledas, o sniegas kartais sužiba kibirkštėle – prie lempučių jų spalva.
- Sniegu rieda žaisliukai.
- Vaikšto sniego seniai, mėtosi gniūžtėmis. Juos galima pačiupti pele už šaliko.
- Seniai spardo žaisliukus, paslysta, šaudo konfeti, rankoje laiko šluotą, čiaudo, o susidūrę – subyra.
- Ilgai stovintis senis užsnūsta: kyla „z“ raidės, pabudęs apsidairo. Seniai stengiasi nesustoti už eglių, o užlipęs ant pusnies krašto senis gali nuvirsti ir subyrėti. Iš aukštai nukritęs senis palieka sniege duobę.
- Sniego valytuvai stumia sniego krūvą, o kartu ir pakeliui pasitaikiusius žaisliukus. Krūva gyva: prie verstuvo ji vartosi, nuo jos rieda grumsteliai, lekia purslai, o kas netelpa – virsta per viršų. Kartais valytuvas sustoja pasisveikinti su seniu, o šis pamojuoja.
- Pajudinus ar uždarius langą, jo sniegas nubyra ir krisdamas ištirpsta, pabyra ir ledo šukelės.
- Retkarčiais atskrenda žiburėliai – šviesos kamuoliukai ir žvaigždelės. Žvaigždelė nutupia ant eglės viršūnės – tada sužimba visos tos eglės lemputės. Kartais ji pasidalija į kelias žvaigždeles, kurios nuskrenda ant kitų eglių.
- Ekrano šonuose kabo girliandos su klasikinėmis arba smailiomis lemputėmis.
- Galima įjungti nakties foną, kad sniegas matytųsi ir ant šviesaus darbalaukio: žvaigždės, mėnulis, šiaurės pašvaistė, sutemos, Paukščių Takas, kaimelis ar priešaušris. Fonai gali keistis savaime, o įjungti ar pakeisti foną galima ir iš meniu prie laikrodžio.
- Yra paruošti nustatymų rinkiniai: nuo ramaus snygio iki pūgos, o „Žiemos naktis“ paverčia didelį ekraną žiemos vaizdu.
- Sąsaja lietuvių arba anglų kalba.

<img width="1507" height="933" alt="pythonw_cIfodsIb0n" src="https://github.com/user-attachments/assets/aeb32bc5-2527-4def-ba36-a677308d6800" />

## Reikalavimai

- Windows 10 arba 11.
- Python 3 su tkinter (įprastas diegimas iš [python.org](https://www.python.org/)). Papildomų bibliotekų nereikia.

## Paleidimas

```
py Sniegas.pyw
```

Arba dukart spustelėkite `Sniegas.pyw`. Programos piktograma atsiranda prie laikrodžio. Spustelėjus ją, atidaromi nustatymai.

## Kompiliavimas į .exe

Jei norite, kad programa veiktų be įdiegto Python:

```
py -m pip install pyinstaller
py Sniegas.pyw --ikona
py -m PyInstaller --onefile --noconsole --icon sniegas.ico --name Sniegas Sniegas.pyw
```

Paruoštas `Sniegas.exe` bus aplanke `dist`.

## Nustatymai ir diagnostika

- Nustatymai saugomi šalia programos, faile `sniegas_nustatymai.json`. Jei ten rašyti negalima (pvz., `Program Files`), jie saugomi `%APPDATA%\Sniegas`.
- Nustatymus galima eksportuoti ir importuoti skiltyje „Kita“.
- Diagnostikos žurnalas įjungiamas lange „Apie…“ → „▸ Diagnostika“ (numatytai jis išjungtas). Žurnalas `sniegas_diagnostika.log` rašomas šalia nustatymų.
- Ten pat – „Našumo testas…“ (~5 min): programa paeiliui įjungia įvairius nustatymus ir matuoja, kiek kiekvienas kainuoja (kadro laikas, procesorius, NVIDIA vaizdo plokštės galia). Rezultatai prirašomi į `sniegas_nasumas.txt` šalia nustatymų, jūsų nustatymai po testo grąžinami.
- Su Python 3.15 ar naujesniu ten pat yra mygtukas „Profilis…“: programa paleidžiama iš naujo su našumo profiliuotuvu, o ją išjungus šalia nustatymų įrašomas `sniegas_profilis.txt` – kurios programos dalys užima daugiausia laiko.

## Autoriai

- Autorius: Vilmantas Ramonas
- Testuotojas: Jonas Ramonas
- Sukurta padedant „Claude“ („Anthropic“) ir „Google Gemini“

## Licencija

[GNU General Public License v3.0](LICENSE) (GPL-3.0). Programą galima laisvai naudoti, keisti ir platinti, bet pakeistos versijos irgi turi būti platinamos su atviru kodu pagal tą pačią licenciją.

---

## English

Sniegas turns the Windows desktop into a winter scene: snowflakes fall over your windows and pile up on top of them and at the bottom of the screen.

- Snowflakes fall and sway: 15 kinds, from simple dots to branched stars and thin needles. They are carried by wind, gusts and eddies.
- Optional smooth flake motion: smooth edges and even movement instead of pixel steps (uses more CPU).
- Snow builds up at the bottom of the screen (above the taskbar) and on top of open windows. Flakes that land slowly sink into the snow.
- Pixel art Christmas trees with blinking lights stand at the bottom; snow settles on their branches.
- Wind blows snow off windows and drifts, ice forms on windows, and the snow now and then sparkles – in the colour of nearby lights.
- Glass baubles roll through the snow.
- Snowmen walk around and throw snowballs; you can grab them by the scarf with the mouse.
- Snowmen kick baubles, slip, shoot confetti, hold a broom, sneeze, and shatter when they collide.
- A snowman standing still for a while dozes off: “z”s float up, and when it wakes it looks around. Snowmen try not to stop behind trees, and one standing on the edge of a drift can topple over and shatter. A snowman that falls from high up leaves a dent in the snow.
- Snowplows push the snow, shoving a heap and any baubles ahead of them. The heap is alive: it rolls at the blade, crumbs tumble down its front, snow sprays up, and whatever does not fit spills over the top. Now and then a plow stops to greet a snowman, who waves back.
- When you move or close a window, its snow crumbles off and melts as it falls, along with a few ice shards.
- Wisps drop by from time to time – balls of light and little stars. A star lands on a tree top and all of that tree’s lights shine; sometimes it splits into several stars that fly off to other trees.
- Light strings with classic or slim bulbs hang along the sides of the screen.
- An optional night background makes the snow visible on a light desktop: stars, moon, northern lights, dusk, Milky Way, a village or before dawn. Backgrounds can change on their own and can also be turned on or switched from the menu next to the clock.
- Ready-made presets, from gentle snowfall to a blizzard; “Winter night” turns a big screen into a winter scene.
- Lithuanian or English interface (switch in the top right corner of the settings window).

### Requirements

- Windows 10 or 11.
- Python 3 with tkinter (the standard installer from [python.org](https://www.python.org/)). No extra packages are needed.

### Running

```
py Sniegas.pyw
```

Or double-click `Sniegas.pyw`. The program icon appears next to the clock; click it to open the settings.

### Building an .exe

To run the program without Python installed:

```
py -m pip install pyinstaller
py Sniegas.pyw --ikona
py -m PyInstaller --onefile --noconsole --icon sniegas.ico --name Sniegas Sniegas.pyw
```

The finished `Sniegas.exe` will be in the `dist` folder.

### Settings and diagnostics

- Settings are saved next to the program in `sniegas_nustatymai.json`. If that folder is not writable (e.g. `Program Files`), they go to `%APPDATA%\Sniegas`.
- Settings can be exported and imported in the “Other” section.
- The diagnostics log is turned on in the “About…” window → “▸ Diagnostics” (off by default). The log `sniegas_diagnostika.log` is written next to the settings.
- The same place has “Performance test…” (~5 min): the program switches through various settings and measures what each one costs (frame time, CPU, NVIDIA graphics card power). Results are appended to `sniegas_nasumas.txt` next to the settings; your own settings are restored afterwards.
- With Python 3.15 or newer there is also “Profile…”: the program restarts under the performance profiler, and when you exit it writes `sniegas_profilis.txt` next to the settings, showing which parts of the program take the most time.

### Authors

- Author: Vilmantas Ramonas
- Tester: Jonas Ramonas
- Made with the help of Claude (Anthropic) and Google Gemini

### License

[GNU General Public License v3.0](LICENSE) (GPL-3.0). You may freely use, modify and distribute the program, but modified versions must also be distributed as open source under the same license.
