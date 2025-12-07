import random

# Pots
por1 = [
    "Etas-Unis (H)", "mexique (H)", "canada (H)", "argentine", "espagne",
    "france", "angleterre", "brazil", "portugal", "pays-bas", "belgique",
    "allemagne"
]
pot2 = [
    "croatie", "maroc", "colombia", "uruguay", "japan", "senegal",
    "suisse", "iran", "autruche", "kore de sud", "australie", "ecuador"
]
pot3 = [
    "norway", "panama", "egypt", "algerie", "scottland", "paragway",
    "tunisie", "cote d'ivoire", "uzbekistan", "qatar",
    "saudi arabia", "south africa"
]
pot4 = [
    "jordan", "cabo verde", "ghana", "curacao", "haiti", "newzeland",
    "Barr.UEFA A", "Barr.UEFA B", "Barr.UEFA C", "Barr.UEFA D",
    "Barr.inter A", "Barr.inter B"
]

# Confédérations
confederation = {
    "Etas-Unis (H)":"CONCACAF", "mexique (H)":"CONCACAF", "canada (H)":"CONCACAF",

    "argentine":"CONMEBOL", "espagne":"UEFA", "france":"UEFA", "angleterre":"UEFA",
    "brazil":"CONMEBOL", "portugal":"UEFA", "pays-bas":"UEFA", "belgique":"UEFA",
    "allemagne":"UEFA",

    "croatie":"UEFA", "maroc":"CAF", "colombia":"CONMEBOL", "uruguay":"CONMEBOL",
    "japan":"AFC", "senegal":"CAF", "suisse":"UEFA", "iran":"AFC", "autruche":"AFC",
    "kore de sud":"AFC", "australie":"AFC", "ecuador":"CONMEBOL",

    "norway":"UEFA", "panama":"CONCACAF", "egypt":"CAF", "algerie":"CAF",
    "scottland":"UEFA", "paragway":"CONMEBOL", "tunisie":"CAF",
    "cote d'ivoire":"CAF", "uzbekistan":"AFC", "qatar":"AFC",
    "saudi arabia":"AFC", "south africa":"CAF",

    "jordan":"AFC", "cabo verde":"CAF", "ghana":"CAF",
    "curacao":"CONCACAF", "haiti":"CONCACAF", "newzeland":"AFC",

    "Barr.UEFA A":"UEFA", "Barr.UEFA B":"UEFA",
    "Barr.UEFA C":"UEFA", "Barr.UEFA D":"UEFA",

    "Barr.inter A":"MIX", "Barr.inter B":"MIX"
}

# Vérification des contraintes
def valid_to_add(group, team):
    team_conf = confederation.get(team, "MIX")
    uefa_count = sum(confederation.get(t) == "UEFA" for t in group)

    if team_conf == "UEFA" and uefa_count >= 2:
        return False

    if team_conf != "UEFA":
        for t in group:
            if confederation.get(t) == team_conf:
                return False

    return True


# Tirage avec backtracking
def fill_groups(groups, pots, index=0):
    if index == len(pots) * 12:
        return True

    pot_number = index // 12
    group_index = index % 12
    
    pot = pots[pot_number]
    group_name = f"Group {chr(65 + group_index)}"

    random.shuffle(pot)

    for team in pot:
        if valid_to_add(groups[group_name], team):
            groups[group_name].append(team)
            pot.remove(team)

            if fill_groups(groups, pots, index + 1):
                return True

            # backtrack
            groups[group_name].remove(team)
            pot.append(team)

    return False


# Initialisation des groupes
groups = {f"Group {chr(65+i)}":[] for i in range(12)}

# Placement automatique des hôtes
groups["Group A"].append("Etas-Unis (H)")
groups["Group B"].append("mexique (H)")
groups["Group C"].append("canada (H)")

hosts = ["Etas-Unis (H)", "mexique (H)", "canada (H)"]
pot1_remaining = [t for t in por1 if t not in hosts]
random.shuffle(pot1_remaining)

# Compléter le pot1
i = 0
for g in groups:
    if len(groups[g]) == 0:  # groupe sans hôte
        groups[g].append(pot1_remaining[i])
        i += 1

# Lancer le tirage complet
pots = [pot2[:], pot3[:], pot4[:]]
fill_groups(groups, pots)

# Affichage final
for g, teams in groups.items():
    print(g, ":", teams)
