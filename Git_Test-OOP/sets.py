#practicing sets for the EECS Final
#unordered, unindexed, no duplicate values

games = {"RDR2", "Fortnite", "Cyberpunk 2077", "RDR2", "Batman Arkham Knight"}
myApps = {"RDR2", "Fortnite", "Google Chrome", "Spotify"}
appUpdate = {"Claude", "Codex"}
games.add("Minecraft")

myApps.update(appUpdate)
print(games.difference(myApps))
for x in myApps:
    print(x)


