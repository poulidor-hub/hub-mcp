# hub-mcp — Serveur MCP du parc POULIDOR

![version](https://img.shields.io/badge/version-0.17.2-blue)

Serveur MCP (Model Context Protocol) exposant **66 outils** au LLM opencode pour piloter
le Hub et les applications du parc POULIDOR : gestion des apps, utilisateurs, backups,
messagerie, audit, découverte de services M2M…

**Stack :** Python ≥ 3.10 · SDK `mcp` (seule dépendance runtime) · transport stdio

---

## Ce que fait hub-mcp

Le serveur permet à un agent IA (opencode) d'agir sur le parc comme le ferait un
administrateur, avec l'authentification M2M de l'application hôte :

| Catégorie | Nb | Exemples |
|---|---|---|
| Apps | 13 | lister/créer/approuver/supprimer, credentials, docker scan |
| Auth | 5 | login, JWKS, token M2M, introspection |
| Utilisateurs | 8 | CRUD, création en masse, rôles par app |
| Backups | 10 | lister/télécharger/restaurer, config, déclenchement |
| Messages | 7 | envoi, boîte de réception, stats |
| Audit | 8 | logs, sessions, erreurs, KPIs |
| Docs / Changelog | 4 | lire la doc intégrée, diff de versions |
| M2M / Découverte | 2 | `hub_discover_services`, `hub_call_service` |
| Atelier | 2 | `hub_atelier_list`, `hub_atelier_close_all` (admin) |
| Système | 7 | santé, config (`hub_config`, `hub_admin_settings`), heure, appel API brut (`hub_raw_call`) |

## Architecture

Le serveur tourne en transport **stdio**, lancé par opencode via un processus
local. Il délègue **100 % des appels** à `backend.hub_client.hub_client`
(singleton FastAPI de l'application hôte). Il a besoin de `backend/` dans le
`sys.path` → conçu pour tourner depuis une app générée par
`HUBapp_TEMPLATE_base`.

```
hub-mcp (stdio)
  └── hub_mcp/tools.py → backend.hub_client.call_hub_endpoint(...)
```

## Place dans le parc

```mermaid
flowchart LR
    AGENT["Agent IA<br/>(opencode)"] <-->|"MCP stdio"| MCP["hub-mcp<br/>66 outils"]
    MCP -->|"hub_client<br/>(M2M)"| HUB["Hub (HUB_base)"]
    MCP -.->|"synchronisé via<br/>make sync-hub-tooling"| TPL["HUBapp_TEMPLATE_base"]
```

- Installé par application (déclaré dans l'`opencode.json` de l'app), il pilote le Hub
  avec l'identité M2M de l'app hôte — jamais avec des credentials en dur.
- La source de vérité est ce dépôt ; une copie synchronisée vit dans le template
  (`HUBapp_TEMPLATE_base/hub_mcp/`) via `make sync-hub-tooling` (vérification :
  `make sync-hub-tooling-check`).

## Démarrage

```bash
pip install -e .[test]        # installation (développement)
python -m hub_mcp.server      # lancement (ou console script : hub-mcp)
pytest                        # tests
```

### Intégration dans une app

L'`opencode.json` de l'app doit déclarer le serveur MCP :

```json
{
  "mcp": {
    "hub": {
      "type": "local",
      "command": ["python3", "-m", "hub_mcp.server"],
      "enabled": true
    }
  }
}
```

La synchro `hub_mcp/*.py` → `HUBapp_TEMPLATE_base/hub_mcp/` est assurée par
`make sync-hub-tooling` depuis le template. Vérifier avec
`make sync-hub-tooling-check` (diff -r).

## Mise à jour d'un déploiement

hub-mcp est consommé par les déploiements via le méta-repo
[POULIDOR](https://github.com/poulidor-hub/POULIDOR) (sous-module) : la mise à jour
d'un déploiement passe par sa racine — `git fetch upstream && git merge --ff-only
upstream/main && git submodule update --init --recursive` — ce dépôt public étant en
lecture seule pour les clients (GitHub le garantit).

## Pour aller plus loin

- [HUBapp_TEMPLATE_base/docs/HUB_MCP.md](https://github.com/poulidor-hub/HUBapp-template/blob/main/docs/HUB_MCP.md) —
  guide d'usage des outils côté agent
- [`hub_mcp/tools.py`](hub_mcp/tools.py) — déclaration des 66 outils (source de vérité)
- Releases : tags `v*` → wheel + sdist attachés à la GitHub Release

---

hub-mcp — logiciel libre distribué sous [licence AGPL-3.0-or-later](LICENSE).
