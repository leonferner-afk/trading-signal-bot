# Tradingbot — köp- och säljsignaler för amerikanska aktier

Boten läser av marknaden efter varje börsdag och säger **vad du ska köpa
och när du ska sälja**. Den handlar **aldrig** själv — du lägger orderna.

- Körs gratis och automatiskt på GitHub Actions (publikt repo = obegränsade minuter).
- Du får **🟢 KÖP NU** och **🔴 SÄLJ NU** som GitHub-notis (mejl/app) och, om du vill, i Telegram.
- Varje beslut följer exakt de regler som backtestats; siffrorna nedan kommer från den forskningen, inte från önsketänkande.

## Varje morgon

05:37 UTC tisdag–lördag (efter att varje amerikansk börsdag stängt):

1. Laddar ned dagsdata för universumet (~100 av USA:s största bolag) och SPY.
2. Stänger positioner i journalen som sålts (vid öppning efter en säljsignal, eller via stop-order).
3. Räknar ut varje akties relativa styrka (6-månadersavkastning som percentil i universumet) och om den ligger över sitt 200-dagars glidande medelvärde.
4. Fattar dagens beslut med regeln nedan och skickar KÖP NU / SÄLJ NU.
5. Skriver en rapport (`reports/ÅÅÅÅ-MM-DD.md` på grenen `bot-state`) och skapar en GitHub-issue när något ska göras.
6. Bygger om **statusappen** (https://leonferner-afk.github.io/trading-signal-bot/): en mobilapp i mäklarstil som går
   att lägga på hemskärmen (manifest + ikon i `app/site_assets/`). Den visar den hypotetiska räknaren, innehav, köp/sälj,
   en kurva mot "allt i S&P 500" och dagens rapport, och läser `status.json` varje gång den öppnas. `enkel.html` är
   samma sak utan JavaScript (`app/dashboard.py`, historiken i `history.json` på `bot-state`). Kräver att GitHub Pages
   är påslaget en gång: Settings → Pages → Source: **GitHub Actions**. Sidan är offentlig, precis som repot, och visar
   bara papperssiffror. Under amerikansk börstid räknar workflowet *Live update* (`live.yml`) om depån och raketkassan
   till senaste kurs ungefär var 15:e minut och publicerar appen igen. Det gör inga beslut och skickar inga notiser;
   besluten tas bara av den dagliga körningen, och bara på stängda börsdagar.
   **Helt live (valfritt):** tryck *Koppla live-kurser* i appen och klistra in en gratis API-nyckel från
   [finnhub.io](https://finnhub.io). Nyckeln sparas bara i webbläsaren på telefonen (aldrig i repot); appen hämtar då
   kurser var 20:e sekund och räknar om depån och raketkassan (valutakursen från senaste publicering).
   **Notiser i appen (valfritt):** öppna appen från hemskärmen (iOS 16.4+), tryck *Slå på notiser*, kopiera
   notis-koden och lägg in den som Actions-secret `WEB_PUSH`. Morgonens depåmeddelande skickas då som notis
   (`app/notify/web_push.py`, egen VAPID-nyckel som skapas i appen). Testa med workflowet *Test app notification*.

Skydd som alltid gäller:

- **Ingen ny handelsdag** (amerikansk helgdag, omkörning) → inga nya beslut, inga notiser.
- **Gammal data** (senaste stängning äldre än 5 dagar) → inga beslut, och du får en varning.
- **Aktie utan data idag** → behålls, och köps inte. Den säljs aldrig på en gissning.
- **Kraschad körning** → du får en issue om det, så en tyst dag aldrig kan misstas för "inga affärer".

## Strategin: momentum-rotation ("trendledare")

Håll de starkaste aktierna så länge de är starka och i upptrend — sälj när de slutar vara det.

- **KÖP** när SPY är över sitt 200-dagars snitt och en aktie ligger över sitt eget 200-dagars snitt och hör till de 20 % starkaste (6 mån). De starkaste köps först, i lediga platser: max 8 innehav, lika stora (1/8 av portföljen var), högst 3 nya köp per dag.
- **SÄLJ** när aktien stänger under sitt 200-dagars snitt eller dess relativa styrka faller under 50 %.
- **Ordrar** läggs vid nästa börsöppning (det boten räknar med). Inget fast kursmål — vinnare får löpa.

## Evidens — ärliga siffror

Forskningen (`python -m app.cli research`, körs automatiskt varje söndag,
fullständig rapport i `research.md` på grenen `bot-state`) testar allt
på 10 års dagsdata med:

- **Realistiska affärer:** köp och sälj vid nästa öppning, 0,20 % kostnad per sida (courtage från ett USD-konto + slippage). 0,40 % (handel från SEK-konto med växling varje gång) och 0,70 % visas också.
- **Jämförelser:** mot SPY, mot ett likaviktat innehav av samma aktier och mot slumpvis valda aktier bland samma kandidater.
- **Datumuppdelning:** reglerna väljs på träning + validering (fram till nov 2024), och den sista perioden (nov 2024–sep 2026) används bara för att rapportera.
- **Kontrollgrupp utan efterhandskunskap:** bolag som var stora **2015**, inte dagens vinnare. Utan den blir resultaten kraftigt missvisande (se nedan).

**Resultat för regeln boten använder (kontrollgruppen, jan 2018 – sep 2026):**

| | Avkastning/år | Största nedgång | Sharpe | Sharpe träning+validering | Sista perioden (nov 2024–) |
|---|---|---|---|---|---|
| SPY (köp och behåll) | +14,5 % | −34 % | 0,81 | 0,76 | +16,7 %/år |
| Samma bolag, likaviktat, utan kostnader | +13,8 % | −37 % | 0,79 | 0,75 | +13,7 %/år |
| **Rotation, topp 8** | **+17,0 %** | **−29 %** | **0,80** | **0,67** | +30,5 %/år |
| … utan sin bästa aktie (DVN) | +14,8 % | | 0,73 | | |
| … med 0,40 % kostnad per sida (SEK-konto) | +16,1 % | | | | |
| … med 0,70 % kostnad per sida | +14,7 % | | | | |

| År | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (t.o.m. sep) |
|---|---|---|---|---|---|---|---|---|---|
| SPY | −6 % | +31 % | +18 % | +29 % | −18 % | +26 % | +25 % | +18 % | +14 % |
| Rotation, topp 8 | −4 % | +8 % | +17 % | +28 % | +0 % | +23 % | +27 % | +22 % | +33 % |

**Ärlig slutsats:**

- **Mot index:** regeln har gett ungefär samma avkastning som index, med något högre årsavkastning och mindre största nedgång men mer svängningar. Ett rekordår som 2019 missade den helt, medan 2022 skyddade den bra.
- **Riskjusterat** (Sharpe 0,80 mot 0,81) har den **inte** slagit SPY, och **ingen** av de 19 testade varianterna klarade de förhandsbestämda kraven:
  - Sharpe över SPY:s,
  - rangordningen bättre än slumpen,
  - inte beroende av en enda aktie,
  - nedgångar nära SPY:s.
- **Rangordningen** slog däremot 100 % av slumpvisa urval bland samma kandidater, så urvalet är inte slump.
- **Tre välkända förbättringar prövades och förkastades:**
  - 12−1-månaders momentum gav +6,4 %/år,
  - månadsvis ombalansering gav +13,8 %/år,
  - volatilitetsjusterad styrka gav +12,8 %/år, men föll till +9,7 % utan sin bästa aktie.

  Regeln behölls därför oförändrad.
- **Snabbare sälj, förregistrerat 2026-11-01** (före första körningen, efter att de fem första live-affärerna
  förlorade 14–29 % var i väntan på 200-dagarssäljet). Två varianter prövas mot samma krav som alla andra:
  - sälj när aktien stänger under sitt 50-dagars snitt,
  - samma sak, men bara efter att innehavet någon gång har stängt minst 30 % över sitt 200-dagars snitt.

  I båda kräver köp också en stängning över 50-dagars snittet. Gränsen på 30 % bestämdes i förväg och justeras
  inte i efterhand. Klarar en variant kraven kan den slås på med `ROTATION_MA50_EXIT=true` (och
  `ROTATION_MA50_AFTER_EXTENSION=0.3`); annars förblir regeln oförändrad. Tidigare prövade fasta stopp på −20 %
  blev sämre (+15,0 % mot +16,2 %/år).

  **Resultat (körning 2026-11-01, kontrollgruppen 2018–2026): båda förkastade.**

  | | Avkastning/år | Största nedgång | Sharpe | Sista perioden |
  |---|---|---|---|---|
  | SPY | +14,9 % | −34 % | 0,83 | +15,2 %/år |
  | Nuvarande regel | +15,9 % | −29 % | 0,76 | +22,4 %/år |
  | Sälj under 50-dagars | +7,2 % | −25 % | 0,47 | −3,1 %/år |
  | Sälj under 50-dagars efter +30 % | +10,6 % | −26 % | 0,63 | +5,0 %/år |

  Nedgångarna blev bara något mindre, men avkastningen halverades nästan. Det snabbare säljet slår ut
  vinnare i vanliga rekyler, och rangordningen slog inte längre slumpen. På hela listan (efterhandsvalda
  tillväxtaktier) såg 50-dagarsvarianten bra ut (+46 %/år), men det är just den efterhandseffekt som
  kontrollgruppen finns för att avslöja. Regeln behålls oförändrad.
- **Den starka sista perioden** (+30,5 % mot +16,7 %) är för kort för att dra slutsatser av.

Boten skriver detta i varje rapport och KÖP-meddelande. Kraven prövas om
automatiskt varje vecka på ny data.

**Varför kontrollgruppen är avgörande:** på hela listan (dagens kända
tillväxtaktier) gav samma regel +32,7 %/år — men med −71 % största nedgång.
Redan ett likaviktat innehav av listan gav +26,5 %/år, eftersom listan är
skriven i efterhand. När NVDA (bara ~18 mdr USD 2015) av misstag låg i
kontrollgruppen gav regeln +22 %/år. När listan rättades försvann större
delen av fördelen.

## Så använder du signalerna

> **Just nu (sedan 2026-11-01, ägarens val): allt på papper.** Ägaren följer rotationen och raketerna utan att
> lägga ordrar. Rapporterna, jämförelsen mot SPY och de hypotetiska kronorportföljerna visar hur det hade gått.

- **🟢 KÖP NU — XYZ:** köp vid börsöppningen, ungefär det antal aktier meddelandet anger (1/8 av portföljvärdet du angett). Ingen stop-order ingår i de testade reglerna — säljet kommer som en SÄLJ NU-signal.
- **🔴 SÄLJ NU — XYZ:** sälj vid börsöppningen.
- **Dagsrapporten** (issue eller `reports/latest.md` på `bot-state`) visar innehav, resultat hittills och vilka aktier som står näst på tur.
- **Mot index:** dagsrapporten avslutas med rotationens resultat sedan första affären bredvid SPY:s under exakt samma dagar, per kalenderkvartal, och vad din fördelning (botens andel + indexfond) gav. Det är måttstocken: bedöm boten över 1–2 år mot SPY, inte per dag eller vecka.
- **Portföljstorlek och fördelning** sätts som repo-variabler (Settings → Secrets and variables → Actions → Variables):
  - `PORTFOLIO_SIZE_USD` är hela portföljen (standard 10 000).
  - `BOT_SHARE_PCT` är den andel boten förvaltar (100 i `daily.yml` sedan 2026-11-03, ägarens val; 25 under 2026-11-01–02).
  - `HYPOTHETICAL_FUND` / `HYPOTHETICAL_FUND_PCT`: vad den hypotetiska kronkassan äger. Sedan 2026-11-03 är det
    100 % Nasdaq 100 (`QQQ`), vinnaren i testet av bot-kandidater (`app/bot_research.py`, körs med
    workflowet *Bot candidates research*). Aktieboten skickar fortfarande sina papperssignaler men styr inte kassan.
  - `HYPOTHETICAL_FUND_STOP` (0.15 sedan 2026-11-10, ägarens val): fonden säljs efter en stängning 15 % under toppen och
    köps tillbaka efter en månadsstängning över 200-dagars snittet (`app/fund_stop.py`, räknas om från starten varje
    körning). Vann testet av stop-loss/take-profit som bäst riskjusterat; take-profit hjälpte inte.
  - `HIDE_DEPOT` (1 sedan 2026-11-17, ägarens val): appen och notiserna visar bara raketkassan; depån räknas vidare i
    bakgrunden. Raketerna följer sedan dess den bredare regeln "slår förväntningarna + minst +10 % på två dagar"
    (`app/live_rockets.py` PAPER_PARAMS) för fler köp och sälj — fortfarande obevisad, bara papper.
  - **Raketstorlek 5 × 2 000 kr** (sedan 2026-12-08, ägarens val efter storlekstestet i `app/research.py`
    `sizing_results`): nya raketer får 20 % av kassan och köps bara när 2 000 kr är lediga; äldre raketer behåller
    1 000 kr tills de säljs (`app/rocket_portfolio.py`). I testet 2017–2026: 5 × 2 000 kr +27,5 %/år, största ras
    −41 %; 10 × 1 000 kr +19,6 %, −40 %; belåning 1,5×/2× gav ras på −57/−71 % och valdes bort.
  - **Nyhetskoll för raketer** (bara information, styr aldrig köp/sälj; `app/news.py`): senaste rubrikerna från
    Finnhub (secret `FINNHUB_API_KEY`) och antal Reddit-inlägg senaste dygnet som nämner aktien. Visas i appen och
    under varje ny raket i morgonnotisen. Kan inte backtestas, därför styr det inget.

  Resten är tänkt att ligga i en S&P 500-fond som boten aldrig rör, och varje köp blir 1/8 av botens del.

## Inställningar (valfria repo-variabler / secrets)

| Namn | Standard | Vad |
|---|---|---|
| `PORTFOLIO_SIZE_USD` (variabel) | 10000 | Hela portföljens värde i USD |
| `BOT_SHARE_PCT` (variabel) | 100 i `daily.yml` och i koden | Andel av portföljen som boten förvaltar (resten: indexfond) |
| `ROCKET_POT_PCT` (variabel) | 0 | Lekpott: andel av portföljen som följer raketregeln med riktiga pengar. Tas från botens del. `0` = raketer bara på papper |
| `ROCKET_POT_PAUSE_PCT` (variabel) | 30 | Nya lekpottsköp pausas när lekpotten har tappat så här mycket, tills pausen hävs medvetet |
| `FEE_BPS` (variabel) | 15 | Courtage per affär i punkter; sätt 35 om du handlar från SEK-konto |
| `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` (secrets) | — | Notiser även i Telegram: skapa en bot via @BotFather, skriv till den, hämta chat-id via `https://api.telegram.org/bot<token>/getUpdates` |
| `TWELVE_DATA_API_KEY` (secret) | — | Reservkälla för kursdata om Yahoo strular (gratis nyckel) |
| `POLICY_MODE` | rotation | `swing` = de gamla stop/mål-signalerna (se nedan varför de inte är standard) |
| `ROTATION_*` | se `app/policy.py` | Ändrar regeln — gör det bara om forskningen stöder den nya varianten |
| `ROTATION_MA50_EXIT`, `ROTATION_MA50_AFTER_EXTENSION` | av, 0 | Den förregistrerade 50-dagarsvarianten (se Evidens). Slå på bara om den klarar kraven |

## Varför inte de gamla swing-signalerna?

Den första versionen skickade klassiska swing-signaler: utbrott eller
momentum med stop-loss på 1,5 × ATR och ett fast mål. I samma test gav
dessa i kontrollgruppen **+3,4 %/år** (Sharpe 0,40) mot SPY:s +15,0 %.
Även slumpvis valda aktier med samma stop/mål-regler gav bara +5,4 %/år.

Problemet är alltså utformningen. Tajta stopp slås ut av vanligt brus,
och kostnaderna för många små affärer äter resten. Dessutom var
signalstrategiernas tajming *sämre* än slumpvisa köpdagar under samma
filter. Läget finns kvar (`POLICY_MODE=swing`) för jämförelse, men det är
inte standard.

## Raketer (stora kurslyft på hög volym) — testat och förkastat

Strategin köper dagen efter ett kurslyft på ≥ 8 % eller ≥ 15 % på minst 3 gånger normal volym, med stark stängning och
pris över 5 $. Den håller med ett släpande stopp på 15 % eller 25 %, i högst 40 dagar. Den prövades mot
förhandsbestämda krav, i jämförelse med **slumpvisa köp i samma aktier med samma säljregel**, 2016–2026 (0,20 % avgift):

| | Snitt per affär | Slumpköp, samma aktier | t-värde mot slump | Portfölj/år | Största nedgång | Sista perioden |
|---|---|---|---|---|---|---|
| +8 %, stopp 15 % | +4,0 % | +2,3 % | −0,2 | +15,6 % | −48 % | −16,1 %/år |
| +15 %, stopp 25 % | +6,8 % | +3,0 % | 0,6 | +14,9 % | −60 % | −11,2 %/år |
| SPY | | | | +15,7 % | −34 % | |

**Resultat:**
- **Mot slumpen:** raketdagen gav ingen mätbar fördel mot att köpa samma aktier på en slumpvis dag. Portföljavkastningen kom från aktielistan, inte från signalen.
- **Storbolag:** bland storbolagen från 2015 var raketköpen *sämre* än slumpen.
- **Risk:** nedgångarna blev mycket större än index, och den senaste perioden var negativ.
- **Beroende av några få aktier:** utan de 3 bästa aktierna föll avkastningen till +6–12 %/år.

**Rapportraketer (PEAD)** testades också: bolaget slår analytikernas vinstförväntningar och aktien stiger under de två dagarna efter rapporten. Köpet sker vid nästa öppning, med släpande stopp på 25 % och max 60 dagars innehav. Den bästa varianten var "slår förväntningarna och stiger ≥ 10 %":

- **Portfölj:** +24,3 %/år (Sharpe 1,01) mot SPY:s +15,7 % (0,90), med största nedgång −43 %.
- **Sista perioden:** +23,4 %/år.
- **Utan de 3 bästa aktierna:** +23,6 %/år.
- **Bland storbolagen från 2015:** fördel mot slumpen.
- **Mot slumpköp i samma aktier:** fördelen på +1,7 % per affär är **inte statistiskt säkerställd** (t = 0,9 i träning och validering, 1,6 över hela perioden, kravet är 2). Den är dessutom den bästa av 8 testade varianter, vilket överskattar den.

Ingen variant klarade alla krav.

**Lekpott (avstängd sedan 2026-11-01, ägarens val; var på 2026-10-26 – 2026-10-31):** raketerna följs nu bara på
papper tills de har bevisat något. En raket som köptes medan lekpotten var på får fortfarande sin säljsignal.
När lekpotten är på följer en andel av portföljen den
strängaste raketvarianten med riktiga pengar. Boten skickar **"🚀 RAKET (lekpott, hög risk) — KÖP XYZ"** med antal
aktier (10 % av lekpotten per raket, högst 10 samtidigt, högst 3 nya per dag, hela aktier) och
**"🔴 SÄLJ NU (lekpott)"** dagen då aktien stänger 25 % under sin högsta stängning eller har hållits i 60
handelsdagar. Rotationen förvaltar då resten av botens andel. Om lekpotten tappar 30 % pausas nya lekpottsköp tills
pausen hävs medvetet (`journal.set_rocket_pot_paused(None)`); öppna raketer säljs som vanligt. Raketer som inte får
plats i lekpotten följs fortfarande på papper.

**Raketportfölj på papper (på kul, sedan 2026-11-01):** en virtuell portfölj på 10 000 följer *varje*
raketsignal, storleksbestämd som i testet (10 % per raket, högst 10 samtidigt, högst 3 nya per dag, i den
ordning boten skickade dem). Dagsrapporten visar den i dollar och den hypotetiska räknaren i kronor
(valutakursen inräknad). Inga riktiga pengar, och regeln är inte bevisad.

**Papperstrading (pågår):** den bästa rapportraketen följs live utan pengar. Varje ny börsdag letar boten efter
aktier som stigit ≥ 10 % på två dagar efter en rapport som slog förväntningarna, och skickar då
**"🚀 RAKET (papper — köp inte)"**. Positionen följs som om den köptes vid öppning, med samma släpande
stopp och tidsgräns som i testet. En avslutad raket ger en notis med resultatet. Pappersresultaten redovisas i ett eget
avsnitt i dagsrapporten och blandas aldrig med dina riktiga resultat. Efter 3–6 månader jämförs de med
testets +6,5 % per affär och slumpköpens +4,4 %; först då avgörs om raketerna får riktiga pengar
(lekpotten, 5 %). Stäng av med repo-variabeln `ROCKETS_MODE=off`.

## Begränsningar — läs detta

- **Historik är ingen garanti.** Strategin har haft långa perioder under index, och dess största nedgång i testet var −29 % (SPY: −34 %).
- **Överlevnadsbias:** gratis data saknar avnoterade bolag. Kontrollgruppen väljer bolag efter storlek 2015 (inte efter vad som hände sedan), men bolag som köpts upp eller avnoterats efter 2015 kan inte hämtas. Det är sannolikt en liten fördel för testet.
- **Kostnader:** testet räknar med 0,20 % per affär och sida, vilket förutsätter att du handlar från ett **USD-konto** (valutakonto hos Avanza eller Nordnet). Då växlar du bara när du sätter in pengar, inte vid varje affär. Från ett vanligt SEK-konto blir det ~0,40 % och cirka 1 procentenhet lägre avkastning per år (+16,1 % i stället för +17,0 %).
- **Skatt** ingår inte. Många affärer i ett vanligt depå-konto beskattas annorlunda än i ett ISK.
- **Universumet** (dagens storbolag i `app/universe.py`) bör uppdateras ungefär en gång per år.

## Köra själv / utveckla

```bash
cd backend
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest -q          # alla tester, syntetisk data, inget nätverk
python -m app.cli daily                # dagens körning lokalt (kräver att Yahoo Finance nås)
python -m app.cli research --years 10  # hela forskningen (~20 min)
```

Workflows: `.github/workflows/daily.yml` (daglig körning), `research.yml`
(forskning varje söndag, publicerar `evidence.json` + `research.md` på
`bot-state`), `diagnose.yml` (felsökning av datakällor).

Kod: `app/rotation.py` (regeln + simuleringen), `app/live_rotation.py`
(dagens beslut), `app/research.py` (all evidens), `app/daily.py`
(körningen), `app/paper_trading/simulator.py` (journalens faktiska
fyllnadspriser), `app/notify/` (meddelanden).

## Absoluta regler

Ingen automatisk handel. Inga påhittade data, backtester eller löften om
vinst. Inga påtvingade dagliga affärer — "inga köp idag" är ett korrekt svar.
Varje siffra kommer från riktig marknadsdata eller är uträknad ur den.
