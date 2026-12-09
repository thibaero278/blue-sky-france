"""Serveurs invités (02/12) : python site/tools/test_invites.py (lupa).

Chaîne rejouée hors jeu : vrai hook circuit_site/BS_invite.lua (faux DCS/net/lfs) → envoi JSON → boîte du relais
(telle que Code.gs la rend à R2D2) → sc.guests / parse_scores / clean_guest / merge du plugin.
Le relais lui-même (vrai Code.gs) est attaqué dans banc-casseur/relais/a14_invites.js.
"""
import importlib.util
import json
import pathlib
import tempfile

from lupa.lua51 import LuaRuntime

ROOT = pathlib.Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location('scores', ROOT / 'bot BS' / 'plugins' / 'bluesky' / 'scores.py')
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)

SCORES = '''Scores = {
    ["Pilote Invité"] = {points = 12, flights = 2, airsol = 4, totalFlightTime = 3600, maxSpeed = 300, grade = "ROOKIE", },
    ["=Formule"] = {points = 1, },
}
'''


def run_hook(scores_text, players):
    """Charge le vrai hook, déroule une vérification et rend le JSON qu'il aurait envoyé (None s'il n'envoie rien)."""
    tmp = pathlib.Path(tempfile.mkdtemp())
    if scores_text is not None:
        (tmp / 'Scores.lua').write_bytes(scores_text.encode('utf-8'))
    lua = LuaRuntime(unpack_returned_tuples=True)
    sent, clock = [], {'t': 0.0}

    def to_py(v):
        if hasattr(v, 'items'):
            d = dict(v.items())
            return [to_py(d[i]) for i in range(1, len(d) + 1)] if d and all(isinstance(k, int) for k in d) else \
                ({} if not d else {k: to_py(x) for k, x in d.items()})
        return v

    g = lua.globals()
    g.py_json = lambda t: json.dumps(to_py(t), ensure_ascii=False)
    g.py_execute = lambda cmd: sent.append(cmd)
    g.py_now = lambda: clock['t']
    g.py_players = lua.table_from({i + 1: n for i, n in enumerate(players)})
    lua.execute(f'''
        lfs = {{ writedir = function() return [[{tmp}\\]] end, tempdir = function() return [[{tmp}]] end }}
        os = {{ execute = py_execute }}
        net = {{ lua2json = py_json, get_server_id = function() return 1 end,
                 get_player_list = function() local l = {{1}} for i = 1, #py_players do l[#l + 1] = i + 1 end return l end,
                 get_name = function(id) return id == 1 and "Serveur dedie" or py_players[id - 1] end }}
        log = {{ write = function() end, INFO = 0 }}
        DCS = {{ getRealTime = py_now, getMissionName = function() return "Blue Sky Caucase" end,
                 setUserCallbacks = function(cb) HOOK = cb end }}
    ''')
    lua.execute(open(ROOT / 'circuit_site' / 'BS_invite.lua', encoding='utf-8').read())
    clock['t'] = 61
    lua.eval('HOOK.onSimulationFrame')()
    if not sent:
        return None, lua, clock, sent, tmp
    assert 'curl.exe' in sent[-1] and 'BS_invite_payload.json' in sent[-1], sent[-1]
    payload = json.loads((tmp / 'BS_invite_payload.json').read_text(encoding='utf-8'))
    return payload, lua, clock, sent, tmp


# 1. Le hook envoie Scores.lua tel quel, le jeton, la mission et les joueurs (sans l'hôte du serveur dédié)
payload, lua, clock, sent, tmp = run_hook(SCORES, ['Pilote Invité', 'Ailier'])
assert payload['type'] == 'invite' and payload['token'] == 'COLLE_ICI_TON_JETON_INVITE', payload
assert payload['scores'] == SCORES and payload['mission'] == 'Blue Sky Caucase', payload
assert payload['online'] == ['Ailier', 'Pilote Invité'], payload['online']

# 2. Rien de changé : pas de nouvel envoi avant le battement de 5 min ; puis envoi forcé
clock['t'] = 125
lua.eval('HOOK.onSimulationFrame')()
assert len(sent) == 1, sent
clock['t'] = 61 + 301
lua.eval('HOOK.onSimulationFrame')()
assert len(sent) == 2, sent

# 3. Fin de mission : dernier envoi, plus personne en ligne
lua.eval('HOOK.onSimulationStop')()
end = json.loads((tmp / 'BS_invite_payload.json').read_text(encoding='utf-8'))
assert len(sent) == 3 and end['online'] in ([], {}), end

# 4. Scores.lua en cours d'écriture ou trop gros : rien n'est envoyé
assert run_hook(SCORES[:-3], [])[0] is None
assert run_hook('x' * 90001 + '}', [])[0] is None
# pas encore de Scores.lua : on envoie quand même les joueurs (scores vide)
p0 = run_hook(None, ['Seul'])[0]
assert p0['scores'] == '' and p0['online'] == ['Seul'], p0

# 5. Côté R2D2 : boîte du relais → entrées valides
now = 1_000_000_000_000
box = {
    'Escadron Test': {'at': now - 60_000, 'mission': 'M', 'online': payload['online'], 'scores': payload['scores']},
    'Vieux': {'at': now - 3_600_000, 'mission': 'M', 'online': ['Fantome'], 'scores': SCORES},   # plus de nouvelles : hors ligne
    'Casse': {'at': now, 'scores': 42},                                                          # scores pas texte : ignoré
    'x' * 41: {'at': now, 'scores': SCORES},                                                     # nom trop long : ignoré
}
gs = sc.guests(box, now)
assert set(gs) == {'Escadron Test', 'Vieux'}, gs
assert gs['Escadron Test']['online'] == ['Ailier', 'Pilote Invité'] and gs['Vieux']['online'] == [], gs
assert sc.guests('forbidden', now) == {} and sc.guests(None, now) == {}

# 6. Fusion : l'invité est un serveur de plus (premier passage = maximum, puis seulement ses gains)
new = sc.clean_guest(sc.parse_scores(gs['Escadron Test']['scores']))
assert new['Pilote Invité']['points'] == 12 and new['=Formule']['points'] == 1, new
total = {'Pilote Invité': {'points': 30, 'flights': 5}}
t1 = sc.merge(total, {}, new, first_read=True)
assert t1['Pilote Invité']['points'] == 30, t1          # déjà plus haut chez Blue Sky : premier passage = maximum
new2 = dict(new, **{'Pilote Invité': dict(new['Pilote Invité'], points=15)})
t2 = sc.merge(t1, new, new2, first_read=False)
assert t2['Pilote Invité']['points'] == 33, t2          # +3 gagnés chez l'invité

# 7. Garde-fous de clean_guest (pas d'anti-triche, juste ne rien casser)
big = {f'P{i}': {'points': 1} for i in range(600)}
big['P0'] = {'points': 10**12, 'grade': 'x' * 61, 'flights': 3, **{f'champ{i}': 1 for i in range(100)}}
big['N' * 61] = {'points': 1}
c = sc.clean_guest(big)
assert len(c) == 500 and 'N' * 61 not in c, len(c)
assert 'points' not in c['P0'] and 'grade' not in c['P0'] and c['P0']['flights'] == 3 and len(c['P0']) <= 60, c['P0']
# 09/12 : compteur en texte, liste ou vide (faisait planter la fusion) : retirés ; vrais textes gardés
c = sc.clean_guest({'T': {'points': '99999', 'kills': [1], 'flights': None, 'serie': 'or',
                          'grade': 'Lt', 'maxSpeedAc': 'F-14B', 'flightTime': 7}})
assert c['T'] == {'serie': 'or', 'grade': 'Lt', 'maxSpeedAc': 'F-14B', 'flightTime': 7}, c['T']
assert sc.merge({'T': {'points': 10}}, {}, c, False)['T']['points'] == 10

print('test_invites OK')
