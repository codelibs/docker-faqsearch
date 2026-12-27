# Upgrading

General update steps are in the "Updating" section of the
[README](README.md#updating). This file lists what a particular version needs.

## Following the Fess 15.11 snapshot

The `main` branch of this repository now follows the in-development build of Fess 15.11.
**To stay on Fess 15.10, use the `15.10.x` branch** (`git fetch && git checkout 15.10.x`).
A snapshot build is not a release: back up the data before you move an existing environment to it.

`.env.example` now pins `FESS_VERSION=snapshot`. `bin/setup.sh` never overwrites your `.env`, so set
`FESS_VERSION=snapshot` there (and remove a `FESS_IMAGE` line you no longer need), then follow
the steps of "To Fess 15.11" below, including fetching the theme again.

`snapshot` is a tag that moves, and `docker compose up` keeps the image that is already on the
machine. Pull it first, so that Fess matches the configuration and the theme that
`bin/setup.sh` fetches from their `main` branches:

```bash
docker compose -f compose.yaml pull fess01
```

## To Fess 15.11

**The hybrid search setting changed.** Fess 15.11 replaces
`content_chunker.search.enabled` and `rank.fusion.engine.enabled` with
`rank.fusion.mode`, and ignores the old ones.
`conf/fess_config.overlay.properties` now sets `rank.fusion.mode=hybrid`. After
changing `FESS_VERSION` in `.env`, run `bash ./bin/setup.sh` so that
`fess_config.properties` is generated again, then recreate `fess01` (the commands
below do both). This setting change needs no reindex. This version of the demo
searches by keyword only on a Fess older than 15.11.

If you set one of the old keys yourself, replace it:

- `rank.fusion.engine.enabled=false` in `conf/fess_config.local.properties`:
  `rank.fusion.mode=legacy` there to keep the same ranking, or remove the line to
  use `hybrid` (`legacy` is deprecated).
- `content_chunker.search.enabled=false` in `system.properties`: remove it, and
  set `rank.fusion.mode=keyword` in `conf/fess_config.local.properties`.

**Fetch the theme again.** `bin/setup.sh` keeps a theme that is already in
`data/fess/themes/helpdesk`, so a stack first set up for Fess 15.10 stays on the
15.10 theme, which has no AI summary card. After changing `FESS_VERSION` in
`.env`:

```bash
rm -rf data/fess/themes/helpdesk
bash ./bin/setup.sh
docker compose -f compose.yaml up -d --force-recreate fess01
```

On Linux the directory belongs to uid 1001, so use `sudo rm -rf`.

`--force-recreate` matters when only the theme changed: a running `fess01` keeps
the removed directory mounted and answers 404 on every page while its health
check stays green.

**Change the `admin` password.** Fess 15.11 lets an account that still has the
shipped password only change it. Access tokens are not affected.
