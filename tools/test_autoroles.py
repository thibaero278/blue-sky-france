"""Test hors Discord des autorôles par réaction (plugins/bluesky/autoroles.py) : python site/tools/test_autoroles.py

Réagir = prendre, retirer = rendre, mêmes chiffres sur deux cartes = rôles différents, groupe exclusif (âge, genre : l'ancienne réaction part), emoji pas proposé enlevé,
rôle dangereux ou au-dessus du bot jamais donné, refus de Discord, mise à jour du salon (accueil + cartes, messages
édités / postés / en trop supprimés, réactions du bot posées, réactions plus proposées enlevées). Faux Discord : rien n'est envoyé.
"""
import asyncio
import importlib.util
import os
import pathlib
import subprocess
import sys

try:
    import discord
except ImportError:   # discord.py est dans le Python du bot (~/.dcssb), pas dans celui de Windows
    bot_py = pathlib.Path(os.environ['USERPROFILE']) / '.dcssb' / 'Scripts' / 'python.exe'
    sys.exit(subprocess.run([str(bot_py), __file__]).returncode)

PLUGIN = pathlib.Path(__file__).parent.parent / 'bot BS' / 'plugins' / 'bluesky'
spec = importlib.util.spec_from_file_location('autoroles', PLUGIN / 'autoroles.py')
ar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ar)

AVIONS = {'title': 'Avions', 'roles': [('🐝', 1), ('🛩️', 2)]}
AGE = {'title': 'Âge', 'exclusive': True, 'roles': [('🧒', 10), ('🔞', 11)]}
GROUPS = [AVIONS, AGE]

# 1. Logique
assert ar.find(AVIONS, '🛩') == 2                             # Discord renvoie l'emoji sans sélecteur de variante
assert ar.find(AVIONS, '💩') is None and ar.find(AGE, '🐝') is None
HELI = {'title': 'Hélicos', 'roles': [('1️⃣', 20)]}
CHASSE = {'title': 'Chasseurs', 'roles': [('1️⃣', 21)]}
assert ar.find(HELI, '1⃣') == 20 and ar.find(CHASSE, '1️⃣') == 21   # même chiffre, carte différente
assert ar.find({'roles': [('🇦', 30), ('🇲', 31)]}, '🇲') == 31   # lettres (carte Avions)
assert ar.changes(set(), 1, AVIONS, True) == ({1}, set())
assert ar.changes({2}, 1, AVIONS, True) == ({1}, set())          # groupe normal : on cumule
assert ar.changes({1}, 1, AVIONS, False) == (set(), {1})
assert ar.changes({10}, 11, AGE, True) == ({11}, {10})           # exclusif : majeur remplace mineur
assert ar.changes(set(), 1, AVIONS, False) == (set(), set())


# 2. Faux Discord
class Role:
    def __init__(self, rid, name, pos=1, perms=None, managed=False):
        self.id, self.name, self.position, self.managed = rid, name, pos, managed
        self.permissions = perms or discord.Permissions.none()
        self.mention = f'<@&{rid}>'

    def is_default(self):
        return self.id == 0

    def __ge__(self, other):
        return self.position >= other.position


BOT_TOP = Role(500, 'Bot', pos=50)
ROLES = {20: Role(20, 'Chinook'), 21: Role(21, 'F-14'), 1: Role(1, 'F-18'), 2: Role(2, 'Warbirds'), 10: Role(10, 'Mineur'), 11: Role(11, 'Majeur'),
         66: Role(66, 'CAG', perms=discord.Permissions(ban_members=True)), 77: Role(77, 'Trop haut', pos=60)}
CALLS = []


class Member:
    def __init__(self, mid, roles, fail=False, bot=False):
        self.id, self.roles, self.fail, self.bot, self.top_role = mid, [ROLES[r] for r in roles], fail, bot, BOT_TOP

    async def add_roles(self, *roles, reason=None):
        if self.fail:
            raise discord.Forbidden(type('R', (), {'status': 403, 'reason': 'x'})(), 'Missing Permissions')
        self.roles += roles

    async def remove_roles(self, *roles, reason=None):
        self.roles = [r for r in self.roles if r not in roles]


BOT_USER = type('U', (), {'id': 0})()


class Guild:
    me = Member(0, [])

    def get_role(self, rid):
        return ROLES.get(rid)

    def get_member(self, _mid):
        return None


class Partial:
    async def remove_reaction(self, emoji, member):
        CALLS.append(('unreact', ar.norm(emoji), member.id))


class Bot:
    user = BOT_USER

    def get_guild(self, _gid):
        return Guild()

    def get_channel(self, _cid):
        return type('C', (), {'get_partial_message': lambda _s, _m: Partial()})()


class Log:
    def __init__(self):
        self.lines = []

    def warning(self, m):
        self.lines.append(m)


def payload(member, emoji, msg=42):
    return type('P', (), {'message_id': msg, 'user_id': member.id, 'guild_id': 1, 'channel_id': 5,
                          'member': member, 'emoji': emoji})()


CARDS = {42: AVIONS, 43: AGE, 44: HELI, 45: CHASSE}


async def react(member, emoji, added=True, msg=None, cards=CARDS):
    CALLS.clear()
    log = Log()
    if msg is None:
        msg = next(i for i, g in cards.items() if ar.find(g, emoji))
    await ar.react(Bot(), cards, payload(member, emoji, msg), added, log)
    return log


async def main():
    m = Member(1, [10])
    await react(m, '🐝')
    assert {r.id for r in m.roles} == {10, 1}
    await react(m, '🛩')                                     # sans sélecteur de variante
    assert {r.id for r in m.roles} == {10, 1, 2}
    await react(m, '🔞')                                     # exclusif : Mineur retiré, sa réaction aussi
    assert {r.id for r in m.roles} == {1, 2, 11} and CALLS == [('unreact', '🧒', 1)], CALLS
    await react(m, '🧒', added=False)                        # suite de l'enlèvement ci-dessus : rien ne bouge
    assert {r.id for r in m.roles} == {1, 2, 11}
    await react(m, '🐝', added=False)
    assert {r.id for r in m.roles} == {2, 11}

    # emoji pas proposé : enlevé ; autre message ou réaction du bot : ignorés
    await react(m, '1️⃣', msg=44)
    await react(m, '1️⃣', msg=45)
    assert {r.id for r in m.roles} == {2, 11, 20, 21}, [r.id for r in m.roles]
    await react(m, '1️⃣', added=False, msg=44)
    assert {r.id for r in m.roles} == {2, 11, 21}
    m.roles = [ROLES[2], ROLES[11]]
    await react(m, '💩', msg=42)
    assert CALLS == [('unreact', '💩', 1)] and {r.id for r in m.roles} == {2, 11}, CALLS
    await react(m, '🐝', msg=99)                              # pas une carte
    await react(m, '🧒', msg=42)                              # emoji d'une autre carte
    assert ('unreact', '🧒', 1) in CALLS
    await react(Member(0, []), '🐝')
    await react(Member(3, [], bot=True), '🐝')
    assert {r.id for r in m.roles} == {2, 11}

    # rôle de modération ou au-dessus du bot mis dans la config par erreur : jamais donné
    for bad in (66, 77):
        await react(m, '🚨', msg=50, cards={50: {'roles': [('🚨', bad)]}})
        assert bad not in {r.id for r in m.roles}

    # Discord refuse : journal
    log = await react(Member(2, [], fail=True), '🐝')
    assert log.lines and 'refusé' in log.lines[0], log.lines

    # 3. Salon : 3 vieux messages du bot (anciens boutons, un en trop), dont un avec une réaction plus proposée
    log = []

    class Reaction:
        def __init__(self, emoji, me):
            self.emoji, self.me = emoji, me

    class Msg:
        n = 100

        def __init__(self, author, reactions=()):
            Msg.n += 1
            self.id, self.author, self.reactions = Msg.n, author, list(reactions)

        async def edit(self, content, embed, view, **_):
            assert content is None and view is None
            log.append(('edit', embed.title, embed.description))

        async def delete(self):
            log.append(('delete',))

        async def add_reaction(self, e):
            log.append(('react', ar.norm(e)))

        async def clear_reaction(self, e):
            log.append(('clear', ar.norm(e)))

    old = [Msg(BOT_USER), Msg('membre'), Msg(BOT_USER, [Reaction('🐝', True), Reaction('💩', False)]), Msg(BOT_USER)]

    class Channel:
        guild, name = Guild(), 'roles'

        async def history(self, **_):
            for x in old:
                yield x

        async def send(self, embed, **_):
            log.append(('send', embed.title))
            return Msg(BOT_USER)

    bot = type('B', (), {'user': BOT_USER, 'get_channel': lambda _s, _i: Channel()})()
    reports = []

    async def report(msg):
        reports.append(msg)

    cfg = {'channel': 1, 'title': 'Choisis tes rôles', 'text': 'Salut',
           'groups': [{'title': 'Avions', 'text': 'Tes avions', 'roles': [('🐝', 1), ('🛩️', 2), ('🚨', 66), ('🐝', 10), ('❓', 404)]},
                      AGE]}
    res, ids = await ar.sync(bot, cfg, 'https://site/', report)
    assert res == '#roles : accueil + 2 carte(s), 4 rôle(s) (3 édité(s), 0 posté(s), 0 supprimé(s))', res
    assert log[0] == ('edit', 'Choisis tes rôles', 'Salut'), log
    assert log[1] == ('edit', 'Avions', 'Tes avions\n\n🐝   <@&1>\n🛩️   <@&2>'), log[1]
    assert log[2:5] == [('clear', '💩'), ('react', '🛩'), ('edit', 'Âge', '<@&10>'.join(['🧒   ', '\n🔞   <@&11>']))], log
    assert log[5:] == [('react', '🧒'), ('react', '🔞')], log           # 🐝 déjà mise par le bot : pas reposée
    assert ids == {old[2].id: cfg['groups'][0], old[3].id: AGE}          # l'accueil n'est pas une carte
    assert len(reports) == 3 and 'modération' in reports[0] and 'déjà pris sur cette carte' in reports[1] and 'introuvable' in reports[2], reports

    log.clear()
    old.clear()
    res, ids = await ar.sync(bot, cfg, '', report)   # salon vide : tout est posté
    assert [x[0] for x in log if x[0] != 'react'] == ['send', 'send', 'send'] and len(ids) == 2, log
    lost = type('B', (), {'user': BOT_USER, 'get_channel': lambda _s, _i: None})()
    assert (await ar.sync(lost, cfg, '', report))[0] == 'salon introuvable' and 'introuvable' in reports[-1]
    assert (await ar.sync(bot, {'channel': -1}, '', report))[0] == 'coupés (channel: -1)'


asyncio.run(main())

# commands.py appelle react() avec le bon nombre d'arguments (25/11 : 6 au lieu de 5, chaque réaction plantait)
import ast, inspect
calls = [n for n in ast.walk(ast.parse((PLUGIN / 'commands.py').read_text(encoding='utf-8')))
         if isinstance(n, ast.Call) and ast.unparse(n.func) == 'autoroles.react']
assert len(calls) == 2, len(calls)
for c in calls:
    inspect.signature(ar.react).bind(*c.args, **{k.arg: None for k in c.keywords})
print('OK autoroles')
