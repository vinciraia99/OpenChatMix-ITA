"""Controlla dei file con VirusTotal e scrive l'esito in Markdown. Esce con un errore se uno non passa.

Un file non passa se lo segnala uno degli antivirus principali (MAIN) o se le segnalazioni sono piu' di TOLERATED:
gli exe non firmati ricevono spesso qualche falso positivo dai motori minori.

Uso: VT_API_KEY=... python .github/sync/virustotal.py esito.md file...
"""
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
import uuid

API = 'https://www.virustotal.com/api/v3'
MAIN = {'Microsoft', 'Kaspersky', 'BitDefender', 'ESET-NOD32', 'Sophos', 'Symantec', 'Avast', 'AVG', 'TrendMicro', 'Malwarebytes'}
TOLERATED = 2
MIN_ENGINES = 40  # Con meno risposte l'analisi non e' completa.
PAUSE = 16  # La chiave gratuita permette 4 richieste al minuto.
WAIT = 25 * 60


def request(url, data=None, headers=None):
    time.sleep(PAUSE)
    call = urllib.request.Request(url, data=data, headers={'x-apikey': os.environ['VT_API_KEY'], **(headers or {})})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(call, timeout=180) as answer:
                return json.load(answer)
        except urllib.error.HTTPError as error:
            if error.code != 429 and error.code < 500 or attempt == 3:
                raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == 3:
                raise
        time.sleep(60)


def upload(path, content):
    url = f'{API}/files'
    if len(content) > 32_000_000:
        url = request(f'{API}/files/upload_url')['data']
    border = uuid.uuid4().hex
    name = os.path.basename(path)
    body = (f'--{border}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\n'
            f'Content-Type: application/octet-stream\r\n\r\n').encode() + content + f'\r\n--{border}--\r\n'.encode()
    return request(url, body, {'Content-Type': f'multipart/form-data; boundary={border}'})['data']['id']


def analyse(path):
    """I risultati per motore."""
    with open(path, 'rb') as file:
        content = file.read()
    analysis = upload(path, content)
    limit = time.monotonic() + WAIT
    while time.monotonic() < limit:
        found = request(f'{API}/analyses/{analysis}')['data']['attributes']
        if found['status'] == 'completed':
            return hashlib.sha256(content).hexdigest(), found['results']
    raise TimeoutError(f'{path}: analisi non terminata in tempo')


def verdict(results):
    """(passa, segnalazioni, motori che hanno risposto)"""
    flagged = sorted(name for name, result in results.items() if result['category'] in ('malicious', 'suspicious'))
    engines = sum(result['category'] in ('malicious', 'suspicious', 'undetected', 'harmless') for result in results.values())
    return engines >= MIN_ENGINES and len(flagged) <= TOLERATED and not MAIN & set(flagged), flagged, engines


def main():
    report, *paths = sys.argv[1:]
    if not paths:
        sys.exit('Nessun file da controllare.')
    rows, failed = ['| File | VirusTotal | Segnalazioni |', '| --- | --- | --- |'], []
    for path in paths:
        digest, results = analyse(path)
        passed, flagged, engines = verdict(results)
        name = os.path.basename(path)
        rows.append(f"| {name} | [{len(flagged)}/{engines}](https://www.virustotal.com/gui/file/{digest}) | {', '.join(flagged) or 'nessuna'} |")
        if not passed:
            failed.append(name)
    text = '\n'.join(rows) + '\n'
    with open(report, 'w', encoding='utf-8') as file:
        file.write(text)
    print(text)
    if failed:
        sys.exit('Non superano il controllo: ' + ', '.join(failed))


if __name__ == '__main__':
    main()
