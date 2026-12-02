---
description: Bloqué sur le challenge en cours — relit le journal et propose des pistes neuves
---

On est bloqué sur le challenge en cours (`ctf/.current`).

1. Relis `enonce.md` et tout `journal.md`. Fais la liste de ce qui a été essayé et de chaque identifiant trouvé (tableau des pivots).
2. Passe la checklist « Bloqué ? » de `get_playbook("00-methode-generale")` **point par point**, en disant pour chacun si c'est déjà fait (avec la ligne du journal) ou non.
3. Appelle `list_reasoning_patterns()` et retiens les familles de déclics qui collent aux indices mais n'ont **pas** encore été tentées.
4. Relance `search_patterns` avec d'autres mots-clés que ceux déjà utilisés.
5. Propose 3 pistes **nouvelles**, classées, chacune avec l'action concrète. Remets aussi en cause une hypothèse prise pour acquise (région, plateforme, lecture de l'énoncé).
6. Écris le tout dans le journal sous **[impasse]** (ce qui est écarté et pourquoi) puis **[hypothèse]** (les nouvelles pistes).

Contexte éventuel de l'utilisateur : $ARGUMENTS
