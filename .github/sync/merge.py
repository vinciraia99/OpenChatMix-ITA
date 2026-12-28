"""Unisce una release dell'originale (gia' scaricata in FETCH_HEAD) nel ramo corrente, senza fermarsi sui conflitti.

Un file in conflitto torna alla versione dell'originale; poi le modifiche del fork vengono rimesse da EDITS, se mancano.
I file del fork (OWN) restano sempre i nostri. I testi italiani il cui inglese e' cambiato si tolgono da src/i18n_it.h:
al loro posto l'app usa la traduzione dell'originale. Se una modifica indispensabile non trova piu' il suo punto nel
codice prova a rimetterla lo strumento indicato da SYNC_TOOL_PATH; se non ci riesce, lo script esce con un errore e non crea il commit.
Le pipeline e il resto di .github/ restano sempre quelli del fork, anche senza conflitti.

Uso: python .github/sync/merge.py "messaggio del commit"
"""
import json
import os
import re
import subprocess
import sys

OWN = ('.github/', 'installer/', 'src/i18n_it.h')
ENGLISH = 'src/i18n_en.cpp'
ITALIAN = 'src/i18n_it.h'

# (file, testo che c'e' se la modifica e' gia' presente, testo dell'originale, testo del fork, indispensabile)
EDITS = [
    ('src/settings.cpp', 'L"Language", L"it")', 'L"Language", L"en")', 'L"Language", L"it")', True),
    ('src/settings.h', 'Language language = Language::Italian;', 'Language language = Language::English;',
     'Language language = Language::Italian;', True),
    ('src/i18n.cpp', '#include "i18n_it.h"', '#include "i18n_tables.h"\n',
     '#include "i18n_it.h"\n#include "i18n_tables.h"\n', True),
    ('src/i18n.cpp', 'kForkItalian = [] {', 'Language g_language = Language::English;\n',
     '''// This fork's wording of the Italian texts; null where the original's is used.
constexpr TextTable kForkItalian = [] {
    TextTable table{};
    for (const ItalianText& entry : kItalianTexts) {
        table[static_cast<size_t>(entry.id)] = entry.text;
    }
    return table;
}();

Language g_language = Language::Italian;
''', True),
    ('src/i18n.cpp', 'own = kForkItalian[', 'const wchar_t* T(Text text) {\n',
     '''const wchar_t* T(Text text) {
    if (g_language == Language::Italian) {
        if (const wchar_t* own = kForkItalian[static_cast<size_t>(text)]) {
            return own;
        }
    }
''', True),
    ('src/updater.h', 'L"vinciraia99/OpenChatMix-ITA"', 'L"Swiftlyx/OpenChatMix"', 'L"vinciraia99/OpenChatMix-ITA"', True),
    ('src/updater.cpp', '#include <string_view>', '#include <thread>\n', '#include <string_view>\n#include <thread>\n', True),
    ('src/updater.cpp', 'kForkSuffix = L"-itafork"', '    parts.resize(3, 0);\n    return parts;\n',
     '''    parts.resize(3, 0);
    // The releases of this fork: "4.1.1-itafork" is the first one on 4.1.1, "4.1.1-itafork.2" the second.
    constexpr std::wstring_view kForkSuffix = L"-itafork";
    const size_t fork = text.find(kForkSuffix);
    if (fork == std::wstring::npos) {
        parts.push_back(0);
    } else {
        const size_t number = std::min(fork + kForkSuffix.size() + 1, text.size());
        parts.push_back(std::max(1, _wtoi(text.c_str() + number)));
    }
    return parts;
''', True),
    ('tools/infoscreen/main.cpp', 'Info Screen è un componente', ': L"OpenChatMix Info Screen is an add-on',
     ''': PRIMARYLANGID(GetUserDefaultUILanguage()) == LANG_ITALIAN
                        ? L"OpenChatMix Info Screen è un componente per OpenChatMix.\\n\\nAggiungilo in OpenChatMix: "
                          L"Impostazioni → Componenti di terze parti → Aggiungi. OpenChatMix lo avvierà mentre "
                          L"SteelSeries GG è chiuso."
                              : L"OpenChatMix Info Screen is an add-on''', False),
    ('tools/mqtt/main.cpp', 'MQTT è un componente', ': L"OpenChatMix MQTT is an add-on',
     ''': PRIMARYLANGID(GetUserDefaultUILanguage()) == LANG_ITALIAN
                        ? L"OpenChatMix MQTT è un componente per OpenChatMix.\\n\\nAggiungilo in OpenChatMix: "
                          L"Impostazioni → Componenti di terze parti → Aggiungi, e indica lì l'indirizzo del tuo broker "
                          L"MQTT. OpenChatMix lo avvierà mentre SteelSeries GG è chiuso."
                              : L"OpenChatMix MQTT is an add-on''', False),
]


def git(*args, check=True):
    done = subprocess.run(['git', *args], capture_output=True)
    if check and done.returncode:
        sys.exit(f"git {' '.join(args)}: {done.stderr.decode('utf-8', 'replace')}")
    return done.stdout.decode('utf-8') if done.returncode == 0 else None


def read(path):
    try:
        with open(path, encoding='utf-8', newline='') as file:
            return file.read()
    except FileNotFoundError:
        return None


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='') as file:
        file.write(text)


def resolve_conflicts():
    stages = {}
    original = "dell'originale"
    for line in git('-c', 'core.quotepath=off', 'ls-files', '-u').splitlines():
        info, path = line.split('\t', 1)
        stages.setdefault(path, set()).add(info.split()[2])
    for path, found in stages.items():
        own = path.startswith(OWN)
        if ('2' if own else '3') in found:
            git('checkout', '--ours' if own else '--theirs', '--', path)
            git('add', '--', path)
        else:
            git('rm', '-q', '--force', '--', path)
        print(f"Conflitto in {path}: tenuta la versione {'del fork' if own else original}.")


def keep_pipelines():
    """Un file nuovo dell'originale in .github/ potrebbe essere una pipeline che gira con i secret del fork."""
    git('rm', '-r', '-q', '--cached', '--', '.github')
    git('checkout', 'HEAD', '--', '.github')
    git('clean', '-fdq', '--', '.github')


def repaired(missing):
    tool = os.environ.get('SYNC_TOOL_PATH')
    if not tool:
        return False
    done = subprocess.run([sys.executable, tool, 'modifiche'], input=json.dumps(missing).encode(), capture_output=True)
    return done.returncode == 0 and all(present in (read(path) or '') for path, present, *_ in missing)


def apply_edits():
    missing = []
    for path, present, old, new, needed in EDITS:
        text = read(path)
        if text is not None and present in text:
            continue
        newline = '\r\n' if text and '\r\n' in text else '\n'
        old, new = old.replace('\n', newline), new.replace('\n', newline)
        if text is None or text.count(old) != 1:
            if needed:
                missing.append((path, present, old, new))
            else:
                print(f'::warning file={path}::Testo italiano non rimesso: il codice dell\'originale e\' cambiato.')
            continue
        write(path, text.replace(old, new))
        print(f'Modifica del fork rimessa in {path}.')
    if missing:
        if not repaired(missing):
            sys.exit("Il codice dell'originale e' cambiato, queste modifiche del fork vanno riscritte in EDITS:\n" +
                     '\n'.join(f'{path}: {present}' for path, present, *_ in missing))


def restore_banners():
    """L'avviso in cima ai README dell'originale, se un conflitto l'ha tolto."""
    for path in ('README.md', 'README.uk.md'):
        text = read(path)
        ours = git('show', f'HEAD:{path}', check=False) or ''
        banner = re.match(r'> \[!IMPORTANT\]\n(?:>.*\n)+\n', ours)
        if text and banner and 'OpenChatMix-ITA' not in text:
            newline = '\r\n' if '\r\n' in text else '\n'
            write(path, banner[0].replace('\n', newline) + text)


def english_texts(commit):
    """I testi inglesi per nome; None se quella versione non ha ancora un file per lingua."""
    source = git('show', f'{commit}:{ENGLISH}', check=False)
    if source is None:
        return None
    texts, literals = {}, []
    for line in source.splitlines():
        literals += re.findall(r'^\s*(L?"(?:[^"\\]|\\.)*")', line)
        name = re.search(r'",\s*//\s*(\w+)\s*$', line)
        if name:
            texts[name[1]] = ' '.join(literals)
            literals = []
    return texts


def drop_old_translations(base):
    now = english_texts('FETCH_HEAD')
    if not now:
        sys.exit(f'{ENGLISH}: testi inglesi non trovati, il formato e\' cambiato.')
    before = english_texts(base) or {}
    source = read(ITALIAN)
    dropped = []

    def keep(match):
        name = match[1]
        if name in now and (name not in before or before[name] == now[name]):
            return match[0]
        dropped.append(name)
        return ''

    source = re.sub(r'(?ms)^ {4}\{Text::(\w+),.*?"\},\r?\n', keep, source)
    if dropped:
        write(ITALIAN, source)
        print("Testi cambiati nell'originale, ora con la sua traduzione: " + ', '.join(dropped))


def main():
    base = git('merge-base', 'HEAD', 'FETCH_HEAD').strip()
    git('merge', '--no-ff', '--no-commit', 'FETCH_HEAD', check=False)
    if git('rev-parse', '-q', '--verify', 'MERGE_HEAD', check=False) is None:
        sys.exit('Unione non iniziata.')
    resolve_conflicts()
    keep_pipelines()
    apply_edits()
    restore_banners()
    drop_old_translations(base)
    git('add', '--all')
    git('commit', '-q', '-m', sys.argv[1])


if __name__ == '__main__':
    main()
