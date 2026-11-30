# Fractal Minecraft Systems

A [packwiz](https://packwiz.infra.link/) modpack for Minecraft 1.21.1 on NeoForge 21.1.268, built around
Create 6.0.10 and [Solidcore](https://github.com/asyncmeow/solidcore).

The pack lives in [`modpack/`](modpack/) and is published to GitHub Pages on every push to `main`:

```
https://asyncmeow.github.io/fractal-minecraftsystems/pack.toml
```

## Installing

**Prism Launcher:** download
[fractal-minecraftsystems-prism.zip](https://asyncmeow.github.io/fractal-minecraftsystems/fractal-minecraftsystems-prism.zip)
and drag it into Prism (or Add Instance → Import). The first launch downloads every mod; later launches pick
up pack updates automatically. CI rebuilds the zip from `modpack/pack.toml` on every push.

**Setting it up by hand:** use [packwiz-installer](https://packwiz.infra.link/tutorials/installing/packwiz-installer/)
with the URL above. In Prism, add this as the instance's pre-launch command (with
`packwiz-installer-bootstrap.jar` in the instance's `minecraft` folder):

```
"$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://asyncmeow.github.io/fractal-minecraftsystems/pack.toml
```

## Working on the pack

Run packwiz from inside `modpack/`:

```
cd modpack
packwiz mr add <slug>          # add a Modrinth mod
packwiz cf add <url>           # add a CurseForge mod
packwiz update solidcore       # pick up a new Solidcore release
packwiz refresh                # after editing any file by hand
packwiz serve                  # test locally at http://localhost:8080/pack.toml
```

Commit the updated `index.toml` and `pack.toml` along with your changes. CI fails if the index is out of
date. To hold a mod back without deleting it, list its metafile in `modpack/.packwizignore`.

## Workarounds

- `cc-tweaked` is pinned to 1.120.2: 1.121.0 started rejecting turtle/pocket upgrades whose default
  item fails the upgrade's own `isItemSuitable` check. Several UnlimitedPeripheralWorks 1.9.2 upgrades
  (AE2 wireless terminals, Ars Nouveau tomes) fail it, which crashes the server on world load.
  Unpin once UPW releases a fix.
- `power-grid` (Create: Power Grid) is pinned to 0.6.0.1: 0.6.2 needs TFMG 1.3, which isn't published for 1.21.1.
- `sodium` is pinned to 0.8.13: Sable 2.0.6 bundles Veil 4.3.2, which 0.8.14-beta.3 refuses to load with and whose Sodium fluid-renderer mixin fails on 0.8.14-beta.2.
