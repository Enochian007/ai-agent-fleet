# Projects

Rendered from `inventory/projects.json`, generated 2026-11-03.

## QuantumApp

- id: `quantumapp`
- priority: first
- repo_path: `C:\Users\ADMIN\Documents\GitHub\QuantumApp`
- remote: `https://github.com/Enochian007/QuantumApp`
- default_branch: `main`
- production_branch: `main`
- branch_convention: fix: `fix/<card-id>-<slug>`, deps: `deps/<date>-<project>`
- package_manager: null (not read)
- build_command: null (not read)
- test_command: null (not read)
- rule_file: null (not read)
- docs_dir: null (not read)
- public_paths: none read
- tracked_path: null (not read)
- hostnames: none read
- host_project: null (not read)
- environments: none read
- required_env_names: none read
- database_project: null (not read)
- log_surfaces: none read
- domains: none read

The remote at github.com/Enochian007/QuantumApp holds no commits yet, so every field read from code is null until the code is pushed. Source: GitHub API https://api.github.com/repos/Enochian007/QuantumApp re-read 2026-11-02. No Vercel project matches it (Vercel project list read 2026-11-02). The six other Vercel projects were bound below on 2026-11-03 after Dan approved watching all of them.

## AeonPegasus

- id: `aeonpegasus`
- priority: second
- watched: yes, approved by Dan 2026-11-03
- repo_path: `/workspace/aeonpegasus` (box working folder, no git)
- remote: null (no repository linked on Vercel or locally)
- default_branch: null (no git)
- production_branch: null (direct API deploys to production)
- branch_convention: fix: `fix/<card-id>-<slug>`, deps: `deps/<date>-<project>`
- package_manager: null (not read)
- build_command: null (not read)
- test_command: null (not read)
- public_paths: (homepage, see tracked_path)
- hostnames: `aeonpegasus.vercel.app` (certificate expiry not read)
- host_project: `aeonpegasus` (Vercel team team_M1gUfcoqo1BekOPO93DAQUZg)
- environments: production
- tracked_path: `https://aeonpegasus.vercel.app/`
- log_surfaces: host-runtime, https://vercel.com/axiss-projects-b5a335f2/aeonpegasus/logs
- domains: none (vercel.app only)

Vercel project read through the connected Vercel account 2026-11-03 (get_project, team team_M1gUfcoqo1BekOPO93DAQUZg): production alias aeonpegasus.vercel.app, latest production deployment READY, no Git repository linked (deployed by direct API upload), deployment protection off. aeonpegasus/package.json has no real test script (placeholder that exits 1); DEPLOY.md names `node tools/build.js` as the pre-deploy step and `node test.js` as the headless check. curl https://aeonpegasus.vercel.app/ returned 200 on 2026-11-03; /robots.txt and /sitemap.xml returned 404.

## Atlas Game Design Studio

- id: `atlas-game-studio`
- priority: third
- watched: yes, approved by Dan 2026-11-03
- repo_path: `/workspace/game-studio` (box working folder, no git)
- remote: null (no repository linked on Vercel or locally)
- default_branch: null (no git)
- production_branch: null (direct API deploys to production)
- branch_convention: fix: `fix/<card-id>-<slug>`, deps: `deps/<date>-<project>`
- package_manager: null (not read)
- build_command: null (not read)
- test_command: null (not read)
- public_paths: (homepage, see tracked_path)
- hostnames: `atlas-game-studio-lake.vercel.app` (certificate expiry not read)
- host_project: `atlas-game-studio` (Vercel team team_M1gUfcoqo1BekOPO93DAQUZg)
- environments: production
- tracked_path: `https://atlas-game-studio-lake.vercel.app/`
- log_surfaces: host-runtime, https://vercel.com/axiss-projects-b5a335f2/atlas-game-studio/logs
- domains: none (vercel.app only)

Vercel project read through the connected Vercel account 2026-11-03 (get_project, team team_M1gUfcoqo1BekOPO93DAQUZg): production alias atlas-game-studio-lake.vercel.app, latest production deployment READY, no Git repository linked (deployed by direct API upload), deployment protection standard (all except custom domains). static release folder /workspace/game-studio/release with vercel.json; no manifest read. curl https://atlas-game-studio-lake.vercel.app/ returned 200 on 2026-11-03; /robots.txt and /sitemap.xml returned 404.

## I Ching Oracle

- id: `iching-oracle`
- priority: fourth
- watched: yes, approved by Dan 2026-11-03
- repo_path: `/workspace/iching` (box working folder, no git)
- remote: null (no repository linked on Vercel or locally)
- default_branch: null (no git)
- production_branch: null (direct API deploys to production)
- branch_convention: fix: `fix/<card-id>-<slug>`, deps: `deps/<date>-<project>`
- package_manager: `pip`
- build_command: null (not read)
- test_command: null (not read)
- public_paths: (homepage, see tracked_path)
- hostnames: `iching-oracle-kappa.vercel.app` (certificate expiry not read)
- host_project: `iching-oracle` (Vercel team team_M1gUfcoqo1BekOPO93DAQUZg)
- environments: production
- tracked_path: `https://iching-oracle-kappa.vercel.app/`
- log_surfaces: host-runtime, https://vercel.com/axiss-projects-b5a335f2/iching-oracle/logs
- domains: none (vercel.app only)

Vercel project read through the connected Vercel account 2026-11-03 (get_project, team team_M1gUfcoqo1BekOPO93DAQUZg): production alias iching-oracle-kappa.vercel.app, latest production deployment READY, no Git repository linked (deployed by direct API upload), deployment protection standard (all except custom domains). FastAPI app (Vercel framework fastapi); /workspace/iching/release has requirements.txt and pyproject.toml, /workspace/iching/app has pytest.ini and tests/. curl https://iching-oracle-kappa.vercel.app/ returned 200 on 2026-11-03; /robots.txt and /sitemap.xml returned 404.

## AstrologyPro

- id: `astrology-pro`
- priority: fifth
- watched: yes, approved by Dan 2026-11-03
- repo_path: `/workspace/astrology` (box working folder, no git)
- remote: null (no repository linked on Vercel or locally)
- default_branch: null (no git)
- production_branch: null (direct API deploys to production)
- branch_convention: fix: `fix/<card-id>-<slug>`, deps: `deps/<date>-<project>`
- package_manager: null (not read)
- build_command: null (not read)
- test_command: null (not read)
- public_paths: (homepage, see tracked_path)
- hostnames: `astrology-pro-ten.vercel.app` (certificate expiry not read)
- host_project: `astrology-pro` (Vercel team team_M1gUfcoqo1BekOPO93DAQUZg)
- environments: production
- tracked_path: `https://astrology-pro-ten.vercel.app/`
- log_surfaces: host-runtime, https://vercel.com/axiss-projects-b5a335f2/astrology-pro/logs
- domains: none (vercel.app only)

Vercel project read through the connected Vercel account 2026-11-03 (get_project, team team_M1gUfcoqo1BekOPO93DAQUZg): production alias astrology-pro-ten.vercel.app, latest production deployment READY, no Git repository linked (deployed by direct API upload), deployment protection standard (all except custom domains). static release folder /workspace/astrology/release with package.json and vercel.json. curl https://astrology-pro-ten.vercel.app/ returned 200 on 2026-11-03; /robots.txt and /sitemap.xml returned 404.

## Aegis Pegasus

- id: `aegis-pegasus`
- priority: sixth
- watched: yes, approved by Dan 2026-11-03
- repo_path: `/workspace/aegis-pegasus` (box working folder, no git)
- remote: null (no repository linked on Vercel or locally)
- default_branch: null (no git)
- production_branch: null (direct API deploys to production)
- branch_convention: fix: `fix/<card-id>-<slug>`, deps: `deps/<date>-<project>`
- package_manager: null (not read)
- build_command: null (not read)
- test_command: null (not read)
- public_paths: (homepage, see tracked_path)
- hostnames: `aegis-pegasus.vercel.app` (certificate expiry not read)
- host_project: `aegis-pegasus` (Vercel team team_M1gUfcoqo1BekOPO93DAQUZg)
- environments: production
- tracked_path: `https://aegis-pegasus.vercel.app/`
- log_surfaces: host-runtime, https://vercel.com/axiss-projects-b5a335f2/aegis-pegasus/logs
- domains: none (vercel.app only)

Vercel project read through the connected Vercel account 2026-11-03 (get_project, team team_M1gUfcoqo1BekOPO93DAQUZg): production alias aegis-pegasus.vercel.app, latest production deployment READY, no Git repository linked (deployed by direct API upload), deployment protection off. site/ folder deployed by API per DEPLOY.md, with one function api/probe.js; no package.json. curl https://aegis-pegasus.vercel.app/ returned 200 on 2026-11-03; /robots.txt and /sitemap.xml returned 404.

## Atlas Nexus

- id: `atlas-nexus`
- priority: seventh
- watched: yes, approved by Dan 2026-11-03
- repo_path: `/workspace/atlas-nexus` (box working folder, no git)
- remote: null (no repository linked on Vercel or locally)
- default_branch: null (no git)
- production_branch: null (direct API deploys to production)
- branch_convention: fix: `fix/<card-id>-<slug>`, deps: `deps/<date>-<project>`
- package_manager: null (not read)
- build_command: null (not read)
- test_command: null (not read)
- public_paths: (homepage, see tracked_path)
- hostnames: `atlas-nexus-blush.vercel.app` (certificate expiry not read)
- host_project: `atlas-nexus` (Vercel team team_M1gUfcoqo1BekOPO93DAQUZg)
- environments: production
- tracked_path: `https://atlas-nexus-blush.vercel.app/`
- log_surfaces: host-runtime, https://vercel.com/axiss-projects-b5a335f2/atlas-nexus/logs
- domains: none (vercel.app only)

Vercel project read through the connected Vercel account 2026-11-03 (get_project, team team_M1gUfcoqo1BekOPO93DAQUZg): production alias atlas-nexus-blush.vercel.app, latest production deployment READY, no Git repository linked (deployed by direct API upload), deployment protection off. atlas-nexus/package.json has no real test script (placeholder that exits 1). curl https://atlas-nexus-blush.vercel.app/ returned 200 on 2026-11-03; /robots.txt and /sitemap.xml returned 404.
