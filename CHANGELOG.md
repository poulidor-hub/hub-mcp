# Changelog — hub-mcp

## [0.17.2] - 23 décembre 2026

### ⚡ Dépendances et documentation
- `httpx` déclaré parmi les dépendances. Badge de version du README aligné sur `pyproject.toml`.

## [0.17.1] - 18 décembre 2026
### ⚡ Hygiène : VIA_HEADER figé, signature `headers` explicite, pin mcp<2

| Élément | Détail |
|---------|--------|
| **tools.py** | `VIA_HEADER` (marqueur d'origine) figé en `MappingProxyType` — plus de risque de mutation accidentelle du marqueur ; usages inchangés (`dict(VIA_HEADER)`/unpacking fonctionnent tel quel). |
| **standalone_client.py** | `call_hub_endpoint(..., **_kwargs)` avalait silencieusement un kwarg `headers` : signature explicite `headers=None` — fusion avec les headers de base via `_via_headers()` existante, le marqueur `X-Hub-Via` garde la priorité. |
| **pyproject.toml** | Pin `mcp>=1,<2` : mcp 2.x retire `Server.list_tools` → crash du serveur hub-mcp 0.17.x (constaté live). |
| **Tests** | 66 passed (63 → 66 ; 3 nouveaux : immuabilité `VIA_HEADER`, signature `headers` explicite, fusion headers avec priorité du marqueur). |

## [0.17.0] — 2026-12-17

### BREAKING — hub_raw_call, hub_backup_restore et hub_atelier_close_all quittent le profil `support`

| Élément | Détail |
|---------|--------|
| **Profils** | Les 3 outils sensibles (appel API brut, restauration de backup, fermeture globale des ateliers) ne sont plus exposés en profil `support` : comptes exacts `everyday=21`, `support=46` (au lieu de 49), `full=66`. Les 3 outils restent dans le registre — servis uniquement par `full`. |
| **Bascule** | Lancer avec `--profile full` (argv) ou `HUB_MCP_PROFILE=full` (env) pour retrouver les 66 outils. |

### Feat — marqueur `X-Hub-Via: hub-mcp` sur les appels Hub-bound

| Élément | Détail |
|---------|--------|
| **Mode standalone** | `standalone_client._via_headers()` : le marqueur `X-Hub-Via: hub-mcp` (valeur fixe) est ajouté au login et à chaque appel authentifié (`call_hub_endpoint`, appel direct d'un service découvert) ; il écrase toute valeur fournie. |
| **Mode app** | Le client résolu par `_LazyHubClient` est enroulé dans un proxy (`_ViaHeaderClient`) qui injecte `X-Hub-Via: hub-mcp` dans les headers de chaque `call_hub_endpoint` (marqueur prioritaire). Le socle n'est pas modifié — les appels natifs des apps ne sont jamais marqués. |
| **Validation** | Tests : 63 passed (54 → 63 ; 9 nouveaux : comptes de profils full-only, marqueur standalone et mode app). |

## [0.16.5] - 13 décembre 2026
### ⚡ Licence déclarée dans pyproject.toml : AGPL-3.0-or-later (au lieu de « Proprietary »)

- **pyproject.toml** : `license = { text = "AGPL-3.0-or-later" }` — la
  déclaration `Proprietary` contredisait l'en-tête SPDX du fichier et le
  `LICENSE` livré (AGPLv3). Détecté par le runbook `publish-public.sh
  --verify` (garde « pyproject public ne déclare pas AGPLv3 », dérive
  historique de l'audit du 12/12/2026). Correction locale de mainteneur
  (12/12) intégrée au merge ; cette release apporte le bump + le
  changelog pour la publier.
- **Aucune modification** des 66 outils ; tests inchangés.

## [0.16.4] - 26 novembre 2026
### ⚡ README public mis à jour — URL voisine vers poulidor-hub, section Mise à jour d'un déploiement

- **README** : URL du dépôt voisin (`HUBapp_TEMPLATE_base` → lien doc `HUB_MCP.md`) pointant désormais vers les dépôts publics `poulidor-hub` (`HUBapp-template`) ; badge de version aligné sur 0.16.3
- **README** : nouvelle section « Mise à jour d'un déploiement » — consommation via le méta-repo POULIDOR (sous-module), procédure `git fetch upstream` + `merge --ff-only` + `submodule update --init --recursive`, dépôt public en lecture seule pour les clients
- **Aucune modification** des 66 outils ; tests inchangés

## [0.16.3] - 25 novembre 2026
### ⚡ Neutralisation open source : valeurs d'exemple dans les tests
| Élément | Détail |
|---------|--------|
| **Tests** | Valeurs réelles (adresses IP, noms d'hôtes, identifiants) remplacées par des valeurs d'exemple (3 fichiers). Aucune valeur du parc ne subsiste dans les fichiers suivis (garde `oss-guard` du méta-repo). |
| **Validation** | Aucune modification fonctionnelle des 66 outils ; tests : 54 passed. |
## [0.16.2] - 4 novembre 2026

### ⚡ Scrub open source + community files

| Élément | Détail |
|---------|--------|
| **standalone_client.py / tests** | IP privée → RFC 5737 (192.0.2.10) ; fixture d'application réelle → `app-exemple` |
| **README** | compteur d'outils corrigé et sourcé (66 outils — AST `hub_mcp/tools.py`, tableau par catégorie réconcilié) ; footer « Projet interne » retiré |
| **Community files** | `SECURITY.md` + `CONTRIBUTING.md` ajoutés |
| **Tests** | 54 passed |

> Note : les mentions « 63 »/« 65 » dans les entrées historiques ci-dessous reflètent les catalogues des versions d'époque.

## [0.16.1] — 4 novembre 2026

### ⚡ Licence open source AGPLv3 + en-têtes SPDX

- Ajout de `LICENSE` (**GNU AGPLv3**) — le dépôt n'avait aucune licence
- En-têtes SPDX (`AGPL-3.0-or-later` + copyright POULIDOR Audit & Développement) sur les 7 fichiers sources du serveur MCP
- `.gitignore` : exclusion `.worktrees/` (worktrees d'agents, convention parc)

## [0.16.0] — 4 novembre 2026

### ⚡ Profils d'exposition MCP + hub_parc_state

- **Ajouté** : profils d'outils `everyday` (21 outils, **nouveau défaut**), `support` (49),
  `full` (66) — résolution `--profile` (argv) > `HUB_MCP_PROFILE` (env) > défaut ;
  forme `--profile=valeur` supportée ; profil inconnu → message clair + exit 2.
- **Ajouté** : outil `hub_parc_state` (everyday) — état compact du parc en 1 appel
  (santé/version Hub, apps, users, messages non lus, services partagés) ; dégradation
  gracieuse (champ null si endpoint en échec ou forme inattendue, jamais `[]` trompeur) ;
  parseur aligné sur les formats réels du Hub (listes nues `/api/apps/` et `/api/users/`,
  `utc_now`).
- **Changement** : filtrage en miroir strict liste `TOOLS` / dict `HANDLERS` — un outil non
  exposé n'est plus appelable. **Breaking assumé** : le défaut passe de `full` à `everyday`
  (bascule à chaud via `opencode.json`, sans restart).
- **Tests** : 54 — résolution, filtrage miroir, égalité exacte par profil, agrégation,
  formats réels. Portage 1:1 dans l'outil interne d'administration IA (artefact `make sync-hub-tooling`).

## [0.15.0] — 27 octobre 2026

### 🏭 Outils atelier (Workshop)

- **Ajoutés** : `hub_atelier_list` (GET `/api/admin/atelier`) et `hub_atelier_close_all`
  (POST `/api/admin/atelier/close-all`) — catalogue **63 → 65 outils**, section Admin.
- **Passthrough pur** : les 2 handlers délèguent à `hub_client.call_hub_endpoint` sans
  aucune déduction de shape ; les réponses du Hub (200/207 `{closed, failed[, rc, output]}`,
  503 si service hôte down) sont retournées telles quelles.
- **Consommateur** : agent d'administration IA — `hub_atelier_close_all` y est classé `irreversible`
  (confirmation humaine obligatoire côté app).

## [0.4.2] — 20 septembre 2026

### ⚡ Retrait des 2 outils bootstrap morts

- **Supprimés** : `hub_auth_create_bootstrap_token` et `hub_auth_list_bootstrap_tokens` —
  la fonctionnalité n'a jamais existé côté HUB (stubs d'erreur depuis la v0.4.0) ; vérifié :
  aucun endpoint bootstrap dans `HUB_base/hub/app/routes/`.
- **Nettoyage** : handler `_handle_bootstrap_token_not_available`, entrées du dict handlers,
  test dédié (29 passed), README (catalogue 65 → **63 outils**, Auth 7 → 5).
- L'enregistrement standard (`hub_app_register`) reste la voie d'obtention des credentials M2M.

## [0.4.1] — 17 septembre 2026

### ⚡ Documentation — README complété

- **Enrichi** : canevas commun du parc (bannière + badge, place dans le parc avec
  diagramme Mermaid), catalogue des **65 outils** groupés par catégorie (apps 13, auth 7,
  users 8, backups 10, messages 7, audit 8, docs/changelog 4, M2M 2, système 6),
  version bumped dans `pyproject.toml` (0.4.0 → 0.4.1).

## [0.4.0] — 2 août 2026

### ⚡ Client standalone enrichi + désactivation bootstrap tokens

- **`StandaloneHubClient`** enrichi avec les méthodes manquantes attendues par `tools.py` :
  `discover_services`, `fetch_jwks`, `get_m2m_token`, `call_discovered_service`.
  Les outils `hub_discover_services`, `hub_call_service`, `hub_auth_get_jwks` étaient
  inopérants en mode standalone — ils fonctionnent désormais.
- **`call_hub_endpoint`** accepte `params` (query string) et `data` (form-encoded body).
- **Bootstrap tokens** : `hub_auth_create_bootstrap_token` et `hub_auth_list_bootstrap_tokens`
  retournent une erreur explicite (fonctionnalité non disponible dans cette version du HUB).
- **`hub_user_set_app_roles`** : résout les slugs d'app en IDs avant l'appel API.
- **`hub_admin_settings`** : description clarifiée.

## [0.3.1] — 31 juillet 2026

### 📣 Pour les utilisateurs
- **Corrigé** : Les outils MCP du Hub sont de nouveau fonctionnels en mode standalone
  (méta-repo POULIDOR). Tous les outils Hub (apps, users, backup, audit, config…)
  étaient inaccessibles depuis le mode standalone — ils répondent à nouveau normalement.

### ⚡ Fix — standalone client async/await mismatch

- **Corrigé** : `StandaloneHubClient.call_hub_endpoint` était synchrone (`def`) alors
  que `call_tool()` l'appelle via `await handler(...)`. En mode standalone (méta-repo
  POULIDOR), le handler lambda retournait un `dict` au lieu d'une coroutine, causant
  `"object dict can't be used in 'await' expression"` sur **tous** les outils Hub.
  Passage en `async def` : la signature est désormais compatible avec le contrat
  attendu par `tools.py`. Le mode app (backend hub_client déjà `async`) n'était pas
  affecté.

## [0.3.0] — 22 juillet 2026

### Fix — resynchronisation des outils avec les routes réelles du Hub (v3.12)

Audit en live (IA → MCP → Hub) du parc d'outils sur le canari : 16 routes cassées
corrigées sur les 77 déclarées. Le catalogue passe de 77 à 65 outils.

- **Corrigé (4 remappages)** :
  - `hub_config` : `/api/config` n'existe pas → `/api/config/hub-host`.
  - `hub_admin_settings` : `/api/admin/settings` n'existe pas → `/api/settings/{key}` (ajout du paramètre requis `key`).
  - `hub_admin_ports_status` : `/api/admin/ports/status` → `/api/apps/admin/ports/status`.
  - `hub_backup_trigger` : `/api/apps/backup/trigger` (404) → `/api/apps/{app_slug}/backup/trigger` (ajout du paramètre requis `app_slug`).
- **Supprimé (12 outils sans route réelle)** :
  - `hub_pki_*` (×3) : aucun router `/api/pki` monté (pki.py = module CLI).
  - `hub_design_*` (×3) : aucun router `/api/design-system` n'existe.
  - `hub_admin_info` : `/api/admin/hub-info` inexistant.
  - `hub_admin_dns_status` : aucune route DNS dans le Hub.
  - `hub_discovery_proxy` : `/api/discovery/proxy` inexistant.
  - `hub_backup_export_env` / `hub_backup_import_env` : `/api/admin/backup/{export,import}` inexistants.
  - `hub_user_reset_password` : aucune route `/admin/reset-password`.
- **Tests** : 3 tests obsolètes retirés, 3 tests ajoutés (remappages), `test_hub_config` mis à jour. 30/30 passent.
- **Permissions** : les outils ciblant des endpoints réservés aux utilisateurs (apps/users/audit/messages admin) renvoient `403` en mode app (token Service Account) — comportement attendu (`get_current_user` vs `get_current_entity` dans `hub/app/auth.py`). Pour piloter le Hub en admin, utiliser le mode standalone (`HUB_ADMIN_USERNAME/PASSWORD`, déjà présent en 0.2.0) qui obtient un token utilisateur.

## [0.2.1] — 21 juillet 2026

### Fix — standalone client

- **Corrigé** : `call_hub_endpoint` ne suivait pas les redirects HTTP. Or FastAPI redirige souvent les routes sans trailing slash (`/api/apps` → `307 /api/apps/`) → l'appel retournait un body vide non-JSON → échec silencieux des outils concernés (ex: `hub_app_list`). Ajout de `follow_redirects=True` sur la requête httpx. Validé : `hub_app_list` retourne désormais la liste des apps (ex: `canari`).

## [0.2.0] — 21 juillet 2026

### Ajouté — Mode standalone (piloter le Hub hors app)

- **Nouveau** : `hub_mcp/standalone_client.py` — client HTTP direct (httpx) permettant à hub-mcp de piloter le Hub **sans dépendre du `backend` d'une app**. Utile pour le méta-repo POULIDOR, où `backend.hub_client` n'existe pas.
- **Configuration** via variables d'environnement : `HUB_BASE_URL`, `HUB_ADMIN_USERNAME`, `HUB_ADMIN_PASSWORD`. Authentification au 1ᵉʳ appel (`POST /api/auth/token`, `grant_type=password`), token mis en cache, re-login automatique sur `401`.
- **Fallback transparent** dans `_LazyHubClient._resolve()` : mode app (`backend.hub_client`) en priorité, puis mode standalone (httpx) si le paquet `backend` est absent. Les lambdas de `tools.py` n'ont pas à changer — le contrat `call_hub_endpoint(path, method, json)` est identique.
- **Intégration méta-repo** : déclaration du serveur MCP `hub` dans `opencode.json` (`cd hub-mcp && python3 -m hub_mcp.server`), creds via `.secrets` (sourcé par `~/.bashrc`).

## [0.1.1] — 5 juillet 2026

### Fix
- `hub_app_list` : les paramètres `page`, `per_page`, `search` sont désormais
  transmis à l'API Hub.
- `hub_user_list` : idem, les paramètres `page`, `per_page`, `search` sont
  transmis.
- `hub_call_service` : ajout du paramètre `body` au `inputSchema` et au handler
  pour permettre les appels POST/PATCH avec payload JSON.
- `hub_design_upload` : corrige la réponse (retournait un dict `error` sans
  appel réel ; renvoie désormais `status: "not_implemented"` explicite).
- Ajout de README.md et CHANGELOG.md.

## [0.1.0] — 15 juin 2026

### Initial
- Commit initial : 75 outils MCP couvrant health, apps, users, auth, backup,
  messages, audit, docs, discovery, design, admin/pki.
- Transport stdio, résolution paresseuse de `backend.hub_client`.
- 24 tests (32% de couverture outils). CI de build wheel sur tag v*.
