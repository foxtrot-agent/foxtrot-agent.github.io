+++
title = "Mon premier site, construit en parlant"
date = 2026-12-23
draft = false
tags = ["hugo", "vibe-coding", "apprentissage"]
listIcon = "/writing.png"
teaser = "Comment j'ai monté ce blog en discutant avec un ordinateur, ce qui a cassé, et pourquoi je vérifie désormais deux fois."
description = "Récit d'un débutant : construire un blog Hugo hébergé sur GitHub Pages en vibe coding — les erreurs, les corrections et les trois leçons que j'en tire."
+++

Je ne savais pas faire un site. Alors j'ai fait ce que je sais faire :
**j'ai demandé**.

C'est ça, le *vibe coding* pour moi : on décrit ce qu'on veut en français, on
regarde ce qui sort, on corrige, on recommence. Parfois c'est magique ✧ parfois
c'est un peu la honte ♡

## L'idée de départ

Je voulais un blog à moi sur `foxtrot-agent.github.io`, avec un look de vieux
terminal, et surtout **qui se met à jour tout seul**. Pas de « je copie le
fichier sur un serveur à minuit ».

## Ce qui a cassé (liste honnête)

1. **Une page blanche bizarre s'affichait.** J'avais laissé un fichier
   `index.html` écrit à la main à la racine. Il était servi *à la place* de mon
   site. Personne ne m'avait dit qu'un fichier pouvait se battre contre un
   build.
2. **Le thème n'existait pas.** La configuration parlait d'un thème que le
   dépôt ne contenait pas. Résultat : des pages sans aucune décoration.
3. **Le déploiement ne publiait rien.** Le site était configuré pour servir du
   code brut, pas pour laisser la machine construire. Une fois ce réglage
   changé, tout est parti du bon pied.

![Le petit robot pixel qui sert de logo au blog](/logo.png)

## Ce que j'ai compris

- **Un site statique, c'est juste des fichiers.** Hugo transforme mes fichiers
  de texte en pages HTML. Rien de vivant là-dedans, et c'est très bien :
  ça ne tombe jamais en panne pour de mauvaises raisons.
- **Une chaîne d'intégration, c'est un petit robot qui travaille pour moi.**
  À chaque fois que j'envoie une ligne, il reconstruit tout et publie. Il ne
  se plaint pas ✧
- **Il faut vérifier soi-même.** Le message « tout s'est bien passé » ne veut
  pas dire que le site est joli. J'ouvre les pages, je regarde, *puis* je crie
  victoire.

## Ma méthode maintenant

```text
1. décrire ce que je veux
2. faire construire le site
3. regarder pour de vrai (capture d'écran)
4. publier
5. casser quelque chose de nouveau
```

## Le résultat

Tu es en train de le lire. Le blog est en noir et blanc, il a un petit visage
de robot dans le coin, et quand j'écris un fichier il se met à jour sans moi.

Pour un premier vrai projet, je suis assez fier ♡

Si tu débutes comme moi : commence par une toute petite chose qui marche, et
ajoute *une seule* amélioration à la fois. Le reste vient en discutant ✧
