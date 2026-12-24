# Anker: maschinelle Verifikation

„Verifiziert" heißt in Odysseus: in Lean geprüft (Regel 10, Marke E4). Die Lean-Werkstatt ist [project-phi](https://github.com/Waschtl904/project-phi); Odysseus verweist dorthin, statt eine zweite Lean-Umgebung zu pflegen.

## Wann eine Behauptung E4 tragen darf

Alle vier Punkte müssen erfüllt sein:

1. Der Lean-Satz steht in einem öffentlichen Repo; Repo, Commit und Satzname sind angegeben.
2. Der Beweis enthält kein `sorry` und keine eigenen Axiome. Ein Axiom-Bericht (`#print axioms`) liegt vor; üblich sind nur `propext`, `Classical.choice` und `Quot.sound`.
3. Ein CI-Lauf oder eine dokumentierte lokale Prüfung zeigt, dass der Commit kompiliert.
4. Die Aussage im Register stimmt mit dem Lean-Satz überein. Das prüft ein Mensch oder ein zweiter Agent (mindestens P1) – denn Lean prüft den Beweis, nicht, ob der Satz das Gemeinte sagt.

## Eintrag im Register

```
Lean: <Repo>@<Commit>, Satz <Name>; Axiome: propext, Classical.choice, Quot.sound; CI: <Link>
```

*Herkunft: project-phi, Claim-Register (etwa PHI-001).*
