# HELLO everyOne on a un projet blackbox car IA qui nous casse la tête et 

**to do:**
la structure du projet
Adapter les paramèteres de ruff qui est relou 
Tester  render AVEC ghcr 
mise à jour du init.sql à chaque fois qu'il y aura une modification 

# Rules 
Non, **assigner** une Pull Request (PR) et **demander une relecture** (review) sont deux choses différentes sur GitHub : tu n'as pas besoin de l'assigner à quelqu'un avant de merger, mais tu **dois** obtenir l'approbation d'un relecteur si ton Ruleset l'exige.

* **Assignees (Assigner) :** indique qui est responsable du suivi ou de la résolution de la PR (souvent toi-même). Ce n'est jamais bloquant pour merger.
* **Reviewers (Relecteurs) :** c'est ce que contrôle ton Ruleset (`Require a pull request before merging` avec `1` approbation). Tant qu'un membre de l'équipe ayant accès en écriture n'a pas cliqué sur **Approve**, GitHub bloque le merge.

### Ce qu'il faut faire concrètement

1. **Assigner :** optionnel (tu peux te laisser toi-même ou ne rien mettre).
2. **Demander la review :** ajoute un coéquipier (R2–R5) dans **Reviewers** (ou envoie-lui le lien de la PR) pour qu'il valide.
3. **Si tu es seul (cas école / blocage temporaire) :** tu peux passer par **Settings → Rules → Rulesets → `protect-main-develop`** pour baisser temporairement les approbations requises ou t'ajouter en bypass, merger ta PR, puis remettre la règle normale ensuite.

self hosted / on premise or cloud 


# Dans le venv afin de pouvoir ajouter le hash automatiquement 
dans le venv on installe : les tools et on compile (modifications de req de txt à in)
pip install pip-tools
pip-compile --generate-hashes requirements.in

image docker = .tar
un projet python sur github que je dois rendre accessible sur une vm donne moi la bonne démarche 

# Installation locale

`
docker compose -f local/docker-compose.yml up -d --build
`