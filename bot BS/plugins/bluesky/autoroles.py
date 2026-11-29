"""Autorôles par réaction : un message d'accueil, puis une carte par groupe (un emoji par rôle). Réagir donne le rôle,
retirer sa réaction le rend.

Réglages : `autoroles` dans bluesky.yaml (salon, accueil, groupes). Les messages du bot dans ce salon sont refaits à
chaque démarrage (édités sur place, dans l'ordre) : le salon ne doit contenir que ses messages.
shortcut: réaction mise pendant que le bot est éteint = pas de rôle (le membre la retire et la remet), à rattraper au démarrage si ça arrive souvent.
"""
import discord

# Un rôle qui donne un de ces droits n'est jamais distribué, même s'il est mis dans la config par erreur.
DANGEROUS = discord.Permissions(administrator=True, manage_guild=True, manage_roles=True, manage_channels=True,
                                ban_members=True, kick_members=True, manage_messages=True, mention_everyone=True,
                                moderate_members=True, manage_webhooks=True, manage_nicknames=True, manage_events=True)
COLOR = 0x2a5ca8   # bleu Blue Sky
MAX_REACTIONS = 20  # limite Discord par message


def norm(emoji) -> str:
    """Discord renvoie parfois l'emoji sans le sélecteur de variante (✈️ / ✈)."""
    return str(emoji).replace('️', '')


def find(group: dict, emoji) -> int | None:
    """Id du rôle d'un emoji sur la carte de ce groupe (les chiffres se répètent d'une carte à l'autre)."""
    e = norm(emoji)
    return next((int(rid) for em, rid in group.get('roles') or [] if norm(em) == e), None)


def changes(have: set[int], rid: int, group: dict, added: bool) -> tuple[set[int], set[int]]:
    """(rôles à donner, rôles à reprendre). Groupe `exclusive` : prendre un rôle rend les autres du groupe."""
    if not added:
        return set(), {rid} & have
    others = {int(i) for _, i in group.get('roles') or []} - {rid} if group.get('exclusive') else set()
    return {rid} - have, others & have


def unsafe(role: discord.Role | None, me: discord.Member) -> str | None:
    """Raison pour laquelle le bot ne doit pas (ou ne peut pas) distribuer ce rôle, None s'il peut."""
    if role is None:
        return 'introuvable sur le serveur'
    if role.is_default() or role.managed:
        return 'rôle géré par Discord ou un autre bot'
    if role.permissions.value & DANGEROUS.value:
        return 'donne des droits de modération'
    if role >= me.top_role:
        return 'au-dessus du rôle du bot (le descendre sous le bot dans Paramètres > Rôles)'
    return None


async def react(bot: discord.Client, cards: dict[int, dict], payload: discord.RawReactionActionEvent,
                added: bool, log) -> None:
    """Réaction ajoutée / retirée sur une carte d'autorôles (cards : id du message → son groupe)."""
    group = cards.get(payload.message_id)
    if group is None or payload.user_id == bot.user.id or not payload.guild_id:
        return
    guild = bot.get_guild(payload.guild_id)
    member = payload.member or guild.get_member(payload.user_id)
    if member is None or member.bot:
        return
    msg = bot.get_channel(payload.channel_id).get_partial_message(payload.message_id)
    rid = find(group, payload.emoji)
    if rid is None:
        if added:   # emoji pas proposé : enlevé, pour que la carte reste propre
            await msg.remove_reaction(payload.emoji, member)
        return
    add, remove = changes({r.id for r in member.roles}, rid, group, added)
    roles_add, roles_remove = [guild.get_role(i) for i in add], [guild.get_role(i) for i in remove]
    bad = [r for r in roles_add + roles_remove if unsafe(r, guild.me)]
    if bad or (added and not add and not remove):
        return
    try:
        if roles_remove:
            await member.remove_roles(*roles_remove, reason='Autorôle')
        if roles_add:
            await member.add_roles(*roles_add, reason='Autorôle')
        if added:   # groupe exclusif : la réaction de l'ancien rôle part avec lui
            for em, i in group.get('roles') or []:
                if int(i) in remove:
                    await msg.remove_reaction(em, member)
    except discord.HTTPException as ex:
        log.warning(f'BlueSky: autorôle {rid} pour {member} refusé ({ex!r})')


def intro_embed(cfg: dict, site_url: str) -> discord.Embed:
    e = discord.Embed(title=cfg.get('title') or 'Choisis tes rôles', description=cfg.get('text') or '', color=COLOR)
    if site_url:
        e.set_thumbnail(url=site_url.rstrip('/') + '/assets/ecusson.png')
    return e


def group_embed(g: dict, roles: list[tuple[str, discord.Role]]) -> discord.Embed:
    lines = '\n'.join(f'{em}   {role.mention}' for em, role in roles)
    e = discord.Embed(title=g.get('title') or 'Rôles', description=f'{g.get("text") or ""}\n\n{lines}'.strip(),
                      color=COLOR)
    if g.get('exclusive'):
        e.set_footer(text='Un seul au choix')
    return e


async def sync(bot: discord.Client, cfg: dict, site_url: str, report) -> tuple[str, dict[int, dict]]:
    """Met le salon à jour : accueil puis une carte par groupe, dans l'ordre. Édite les messages du bot déjà là, poste
    ce qui manque, supprime ce qui dépasse, ajoute les réactions du bot et enlève celles qui ne sont plus proposées.
    Renvoie (bilan, id de chaque carte → son groupe). `report` : alerte staff (salon introuvable, rôle refusé, emoji en double)."""
    if int(cfg.get('channel') or -1) <= 0:
        return 'coupés (channel: -1)', {}
    channel = bot.get_channel(int(cfg['channel']))
    if channel is None:
        await report(f'Autorôles : salon {cfg["channel"]} introuvable (ou invisible pour le bot).')
        return 'salon introuvable', {}
    me = channel.guild.me
    pages = [(intro_embed(cfg, site_url), [], None)]
    for g in cfg.get('groups') or []:
        roles, seen = [], set()
        for em, rid in g.get('roles') or []:
            role = channel.guild.get_role(int(rid))
            why = unsafe(role, me) or ('emoji déjà pris sur cette carte' if norm(em) in seen else None)
            if why:
                await report(f'Autorôles : rôle {rid} ({role.name if role else "?"}) pas proposé : {why}.')
                continue
            seen.add(norm(em))
            roles.append((em, role))
        if len(roles) > MAX_REACTIONS:
            await report(f'Autorôles : « {g.get("title")} » a plus de {MAX_REACTIONS} rôles, la fin est coupée.')
            roles = roles[:MAX_REACTIONS]
        if roles:
            pages.append((group_embed(g, roles), [em for em, _ in roles], g))
    mine = [m async for m in channel.history(limit=50, oldest_first=True) if m.author == bot.user]
    none, cards = discord.AllowedMentions.none(), {}
    for i, (embed, emojis, g) in enumerate(pages):
        if i < len(mine):
            msg = mine[i]
            await msg.edit(content=None, embed=embed, view=None, allowed_mentions=none)
        else:
            msg = await channel.send(embed=embed, allowed_mentions=none)
        wanted = {norm(e) for e in emojis}
        for r in getattr(msg, 'reactions', []):
            if norm(r.emoji) not in wanted:
                await msg.clear_reaction(r.emoji)
        have = {norm(r.emoji) for r in getattr(msg, 'reactions', []) if r.me}
        for em in emojis:
            if norm(em) not in have:
                await msg.add_reaction(em)
        if g:
            cards[msg.id] = g
    for extra in mine[len(pages):]:
        await extra.delete()
    return (f'#{channel.name} : accueil + {len(pages) - 1} carte(s), {sum(len(e) for _, e, _ in pages)} rôle(s) '
            f'({min(len(mine), len(pages))} édité(s), {max(0, len(pages) - len(mine))} posté(s), '
            f'{max(0, len(mine) - len(pages))} supprimé(s))'), cards
