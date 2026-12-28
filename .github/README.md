<p align="center">
  <img src="../assets/OpenChatMix-256.png" width="112" alt="Icona di OpenChatMix">
</p>

<h1 align="center">OpenChatMix ITA</h1>

<p align="center">
  ChatMix leggero per qualsiasi cuffia su Windows: bilancia gioco e chat, elabora il microfono
  e usa la manopola ChatMix delle cuffie SteelSeries Arctis senza SteelSeries GG né Sonar.
</p>

<p align="center">
  <a href="https://github.com/vinciraia99/OpenChatMix-ITA/actions/workflows/build.yml"><img src="https://github.com/vinciraia99/OpenChatMix-ITA/actions/workflows/build.yml/badge.svg" alt="Build"></a>
  <a href="https://github.com/vinciraia99/OpenChatMix-ITA/releases/latest"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fvinciraia99%2FOpenChatMix-ITA%2Fbadge%2Fantivirus.json" alt="Antivirus: esito dell'ultima release"></a>
</p>

<p align="center">
  Italiano · <a href="README.en.md">English</a> · <a href="README.uk.md">Українська</a>
</p>

> [!IMPORTANT]
> **Questo è un fork non ufficiale di [Swiftlyx/OpenChatMix](https://github.com/Swiftlyx/OpenChatMix), tradotto in
> italiano.** Il programma è opera di [Swiftlyx](https://github.com/Swiftlyx), che non è coinvolto in questa versione.
> Rispetto all'originale, il fork:
>
> - usa l'**italiano** come lingua predefinita, con una traduzione propria dell'app;
> - aggiunge un **setup** per installare e disinstallare il programma;
> - aggiunge una **pipeline** GitHub Actions che compila l'exe e il setup e segue le release dell'originale;
> - cerca gli **aggiornamenti** in questo repository, perché quelli originali sostituirebbero la versione italiana.
>
> Gli errori di traduzione o del setup vanno segnalati [qui](https://github.com/vinciraia99/OpenChatMix-ITA/issues). Per
> sostenere il progetto, le donazioni vanno all'autore originale: [Ko-fi](https://ko-fi.com/swiftlyx).

ChatMix bilancia l'audio del gioco e la chat vocale con un solo controllo: da una parte il gioco si alza e la chat si
abbassa, dall'altra il contrario. OpenChatMix lo porta su qualsiasi cuffia o altoparlante, con scorciatoie, rotellina
del mouse, pannello nell'area di notifica o una finestra propria.

<p align="center">
  <img src="images/mixer-it.png" width="260" alt="Pannello del mixer">
  &nbsp;
  <img src="images/headset-it.png" width="260" alt="Impostazioni delle cuffie">
  &nbsp;
  <img src="images/settings-it.png" width="260" alt="Impostazioni">
</p>
<p align="center"><sub>Le immagini mostrano le cuffie simulate dell'anteprima dell'app.</sub></p>

## Funzioni principali

- **Gioco, Chat, Media e Aux**: le app sono divise in gruppi; ChatMix bilancia Gioco e Chat, mentre Media e Aux hanno un
  volume proprio.
- **Impostazioni native delle SteelSeries Arctis**: equalizzatore, microfono, ritorno voce, guadagno, luci, display,
  batteria, spegnimento automatico, wireless e Bluetooth, a seconda del modello.
- **Microfono**: soppressione del rumore, compressore, equalizzatore e plugin VST 2 e VST 3 (serve un cavo audio virtuale).
- **Modalità dispositivi virtuali**: come in Sonar, con equalizzatore parametrico a 10 bande per canale.
- **Profili app**: bilanciamento ed equalizzatori applicati mentre un gioco è in esecuzione.
- **Schermo del GameDAC**: salvaschermo, visualizzatore e componenti Info Screen e GameSense.

L'elenco dei modelli supportati e il loro stato sono in
[Supported headsets](../README.md#supported-headsets) (in inglese).

## Installazione

> [!NOTE]
> **Controllo antivirus:** ogni nuova release viene controllata con Microsoft Defender e VirusTotal **prima** di essere pubblicata, e
> se non supera il controllo non esce. Il badge indica l'esito dell'ultima release e il massimo di segnalazioni su un file:
> qualche sospetto statistico è frequente sugli exe non firmati. I risultati completi sono nelle note della
> [release](https://github.com/vinciraia99/OpenChatMix-ITA/releases/latest). Nessun antivirus può garantire che un file sia sicuro.

Serve Windows 10 o 11 a 64 bit. Dalla pagina [Releases](https://github.com/vinciraia99/OpenChatMix-ITA/releases/latest) scarica uno di questi file:

| File | A cosa serve |
| --- | --- |
| `OpenChatMix-<versione>-Setup.exe` | **Consigliato.** Installa il programma, senza diritti di amministratore, con i componenti facoltativi e il disinstallatore |
| `OpenChatMix.exe` | Versione portatile: si avvia senza installazione |
| `OpenChatMix-<versione>-win-x64.zip` | Versione portatile con README e licenze |

Il setup è in **italiano, inglese e ucraino**: la lingua si sceglie all'avvio.

<p align="center">
  <img src="images/setup-components-it.png" width="32%" alt="Setup: scelta dei componenti">
  <img src="images/setup-options-it.png" width="32%" alt="Setup: rimozione facoltativa di SteelSeries GG">
  <img src="images/setup-done-it.png" width="32%" alt="Setup: installazione completata">
</p>

Se SteelSeries GG è installato, il setup propone anche di **rimuoverlo**: la casella è facoltativa e disattivata. Se la
scegli, alla fine si apre il disinstallatore ufficiale di SteelSeries, dove confermi tu. Tieni GG se ti serve per altri
dispositivi SteelSeries o per aggiornare il firmware.

L'**equalizzatore** è già nell'app. Quello di Gioco e Chat usa la modalità dispositivi virtuali, che richiede due
[cavi audio virtuali](../README.md#virtual-device-mode); l'elaborazione del microfono ne richiede uno. La licenza di VB-CABLE
non permette di installarli da un altro setup, quindi l'ultima pagina può aprire il [sito ufficiale](https://vb-audio.com/Cable/).

Poi:

1. Chiudi del tutto SteelSeries GG (icona nell'area di notifica → Exit) e disattivalo in *Gestione attività → App di
   avvio*: GG e OpenChatMix non possono controllare le cuffie insieme.
2. In *Impostazioni → Sistema → Audio* scegli come uscita le cuffie stesse, non *SteelSeries Sonar – Gaming*.
3. Avvia OpenChatMix e fai clic sull'icona a due barre nell'area di notifica.

I file non sono firmati digitalmente, quindi SmartScreen può chiedere conferma (*Ulteriori informazioni → Esegui
comunque*). Puoi confrontare `Get-FileHash` con `SHA256SUMS.txt` della stessa release.

Il setup può installare solo per te oppure per tutti gli utenti, in `C:\Program Files`. Nel secondo caso Windows chiede i
diritti di amministratore una volta, durante l'installazione; il setup dà poi al tuo account il permesso di scrivere nella
cartella di OpenChatMix, così gli aggiornamenti dall'app non li chiedono più.

Se usavi già OpenChatMix, le impostazioni restano, lingua compresa: per passare all'italiano vai in
*Settings → General → Language*. La disinstallazione non cancella le impostazioni in `%APPDATA%`.

## Guida rapida

- **Bilanciare gioco e chat**: manopola ChatMix delle Arctis, `Ctrl + Alt + ←` / `→` (`↓` riporta in pari), cursore nella
  scheda *Mixer* o rotellina del mouse (*Impostazioni → Scorciatoie → Rotellina del mouse*).
- **Scegliere le app di chat**: *Mixer → Gruppi → Chat → Aggiungi*. Tutto il resto segue Gioco.
- **Musica e video**: attiva il gruppo Media in *Impostazioni → Audio*.
- **Pulire il microfono**: installa [VB-CABLE](https://vb-audio.com/Cable/), attiva *Impostazioni → Microfono → Elabora il
  microfono* e scegli *CABLE Output* come microfono in Discord.
- **Soppressione del rumore con IA**: il plugin `DeepFilterNet-OpenChatMix.dll` si scarica dalle
  [release originali](https://github.com/Swiftlyx/OpenChatMix/releases/latest).

Le guide complete sono nel [README originale in inglese](../README.md): [modalità dispositivi virtuali](../README.md#virtual-device-mode),
[equalizzatore](../README.md#equalizer), [microfono](../README.md#microphone),
[Info Screen](../README.md#info-screen-add-on-arctis-nova-pro), [MQTT](../README.md#mqtt-add-on-home-assistant) e
[risoluzione dei problemi](../README.md#troubleshooting).

## Compilazione

Servono Visual Studio 2022 o successivo (o i Build Tools) con il carico di lavoro C++ e, per il setup,
[Inno Setup 6](https://jrsoftware.org/isinfo.php).

```bat
build.bat                               :: compila build\OpenChatMix.exe
powershell -File installer\build.ps1    :: compila tutto e crea in dist\ exe, zip, setup e checksum
```

## Sincronizzazione con l'originale

Ogni 6 ore [`sync.yml`](workflows/sync.yml) controlla se l'originale ha pubblicato una nuova release. Se c'è:

1. un controllo automatico esamina le modifiche: se trova codice sospetto non viene unito nulla; se non è disponibile restano gli
   antivirus del punto 3;
2. le modifiche vengono unite; i testi nuovi vengono tradotti in automatico e il setup aggiornato;
3. exe e setup vengono compilati e controllati su un ramo di prova; se la compilazione fallisce, la pipeline prova a correggerla;
4. solo se tutto passa le modifiche arrivano su `main` ed esce la nuova release.

L'app la propone da sola, perché controlla le release di questo repository una volta al giorno. Se qualcosa va storto viene
aperta una segnalazione.

Prima di ogni release i file passano da Microsoft Defender e, se è configurato, da VirusTotal: l'esito è nelle note della
release. Sono controlli automatici: riducono i rischi, ma non garantiscono che un file sia sicuro.

A ogni push su `main`, anche con il pulsante **Sync fork** di GitHub, la pipeline [`build.yml`](workflows/build.yml)
ricompila tutto, prova a installare e disinstallare il setup e pubblica una nuova release. La versione è quella
dell'originale con il suffisso `-itafork`, per esempio `4.2.2-itafork`; se la release di quella versione esiste già, i suoi file vengono sostituiti.

- Le modifiche del fork stanno quasi tutte in file separati, per ridurre i conflitti: `src/i18n_it.h` (testi italiani),
  `installer/`, le pipeline e i README in `.github/`.
- Dalla 4.2.0 anche l'originale ha l'italiano (`src/i18n_it.cpp`): i testi che mancano in `src/i18n_it.h`, compresi quelli
  nuovi, usano la sua traduzione.
- Se GitHub segnala conflitti, **non** scegliere *Discard commits*: cancellerebbe la traduzione. Avvia
  invece [`sync.yml`](workflows/sync.yml), che li risolve da sola e rimette le modifiche del fork.

## Licenza e avvertenze

[MIT](../LICENSE) © 2026 Swiftlyx. Le licenze del codice di terze parti sono in
[THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md); i ringraziamenti dell'autore nel
[README originale](../README.md#acknowledgements).

Né il progetto originale né questo fork sono affiliati a SteelSeries o approvati da essa. SteelSeries, Arctis, GameDAC,
Sonar e ChatMix sono marchi di SteelSeries ApS. Il software è fornito così com'è, senza garanzie: si usa a proprio rischio.
