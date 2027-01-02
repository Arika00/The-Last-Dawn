# Lignes changées le 02/01/2027 (gardes et E)

- `EpeeCourteCourbes`, `EpeeCourteBouclier`, `EpeeCourteChocs` : remplacés (fichiers à côté).
- `EpeeCourteCle.installer` : `A.dir_ArmingSword_technique_DROITE = geste(A.dir_ArmingSword_light_DROITE, "E", { dur, fw, fa, akind = "technique" })`, durées de `CombatRules.timing("ArmingSword", "technique")`.
- `CombatConfig.WEAPONS.ArmingSword.technique` : bloc du 26/12 remis.
- `CombatClient` : `TechniqueA.TECHNIQUES.ArmingSword`, sans effet si `BouclierBras` est au bras.
