# Upgrading

General update steps are in the "Updating" section of the
[README](README.md#updating). This file lists what a particular version needs.

## To Fess 15.11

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

**For a snapshot build**, set `FESS_IMAGE=ghcr.io/codelibs/fess:snapshot` in
`.env` as well: there is no `15.11.0-SNAPSHOT` image tag.

**Change the `admin` password.** Fess 15.11 lets an account that still has the
shipped password only change it. Access tokens are not affected.
