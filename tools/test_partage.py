"""Test hors ligne du bouton FICHIERS / MAJ (sync_share de bot BS/tools/bluesky_control_center.py) : python site/tools/test_partage.py

Faux partage R2D2 (nginx autoindex JSON) en local. fichiers/ : reçu une fois, plus jamais retéléchargé même déplacé ou effacé ;
nouvelle version sur R2D2 = retéléchargée ; liste « déjà reçus » abîmée = pas de plantage. maj/ : remis si le fichier local diffère.
"""
import email.utils
import http.server
import importlib.util
import json
import os
import pathlib
import sys
import tempfile
import threading
import urllib.parse

TOOLS = pathlib.Path(__file__).resolve().parent.parent / 'bot BS' / 'tools'
spec = importlib.util.spec_from_file_location('cc', TOOLS / 'bluesky_control_center.py')
cc = importlib.util.module_from_spec(spec)
sys.modules['cc'] = cc  # dataclass a besoin du module enregistré
spec.loader.exec_module(cc)

with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    share, bot = d / 'partage', d / 'bot'
    (share / 'fichiers' / 'sous').mkdir(parents=True)
    (share / 'maj' / 'plugins').mkdir(parents=True)
    bot.mkdir()

    def poser(rel, texte, date):
        p = share / rel
        p.write_text(texte, encoding='utf-8')
        os.utime(p, (date, date))

    poser('fichiers/Mission BS.miz', 'mission v1', 1_700_000_000)
    poser('fichiers/sous/livree.zip', 'livree', 1_700_000_000)
    poser('maj/plugins/scores.py', 'correctif', 1_700_000_000)

    class Partage(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            p = share / urllib.parse.unquote(self.path.lstrip('/'))
            if p.is_dir():
                corps = json.dumps([{'name': e.name, 'type': 'directory' if e.is_dir() else 'file', 'size': e.stat().st_size,
                                     'mtime': email.utils.formatdate(e.stat().st_mtime, usegmt=True)} for e in p.iterdir()]).encode()
            else:
                corps = p.read_bytes()
            self.send_response(200)
            self.send_header('Content-Length', str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)

    serveur = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Partage)
    threading.Thread(target=serveur.serve_forever, daemon=True).start()
    cc.SHARE_URL = f'http://127.0.0.1:{serveur.server_port}/'
    cc.PROJECT_ROOT = bot
    cc.RECEIVED_DIR = bot / 'Recus de Thibaud'
    cc.RECEIVED_LOG = cc.RECEIVED_DIR / '.deja-recus.json'
    sync = lambda: cc.sync_share(lambda _: None)

    recus, maj = sync()
    assert sorted(recus) == ['Mission BS.miz', 'sous/livree.zip'] and maj == ['plugins/scores.py'], (recus, maj)
    assert sync() == ([], []), 'rien de neuf : rien ne doit être retéléchargé'

    # Weefe range la mission ailleurs et efface la livrée : plus rien ne revient
    (cc.RECEIVED_DIR / 'Mission BS.miz').replace(d / 'Missions de Weefe.miz')
    (cc.RECEIVED_DIR / 'sous' / 'livree.zip').unlink()
    assert sync() == ([], []), 'fichier déplacé ou effacé retéléchargé'

    # nouvelle version sur R2D2 : elle arrive
    poser('fichiers/Mission BS.miz', 'mission v2 plus longue', 1_700_000_500)
    assert sync() == (['Mission BS.miz'], [])
    assert (cc.RECEIVED_DIR / 'Mission BS.miz').read_text(encoding='utf-8') == 'mission v2 plus longue'
    assert sync() == ([], [])

    # maj/ : le bot a écrasé notre correctif -> remis, l'écrasé gardé en .bak
    (bot / 'plugins' / 'scores.py').write_text('version officielle', encoding='utf-8')
    assert sync() == ([], ['plugins/scores.py'])
    assert (bot / 'plugins' / 'scores.py.bak').read_text(encoding='utf-8') == 'version officielle'

    # liste abîmée ou piégée : pas de plantage, au pire un retéléchargement
    for abime in ('pas du json', '[1, 2]', '{"Mission BS.miz": [22, "demain"]}', '{"Mission BS.miz": 5}'):
        cc.RECEIVED_LOG.write_text(abime, encoding='utf-8')
        sync()
        assert sync() == ([], []), abime

    # fichiers présents avant la mise à jour du panneau (la livrée est revenue avec la liste abîmée) : notés sans être retéléchargés
    cc.RECEIVED_LOG.unlink()
    assert sync() == ([], [])
    assert set(json.loads(cc.RECEIVED_LOG.read_text(encoding='utf-8'))) == {'Mission BS.miz', 'sous/livree.zip'}
    serveur.shutdown()

print('OK partage : reçu une fois, déplacé ou effacé pas retéléchargé, nouvelle version reçue, maj/ remise, liste abîmée tolérée')
