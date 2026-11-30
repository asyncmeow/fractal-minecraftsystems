# Fractal Minecraft Systems

A [packwiz](https://packwiz.infra.link/) modpack for Minecraft 1.21.1 on NeoForge 21.1.209, built around
Create 6.0.10 and [Solidcore](https://github.com/asyncmeow/solidcore).

The pack lives in [`modpack/`](modpack/) and is published to GitHub Pages on every push to `main`:

```
https://asyncmeow.github.io/fractal-minecraftsystems/pack.toml
```

## Installing

Use [packwiz-installer](https://packwiz.infra.link/tutorials/installing/packwiz-installer/) with the URL
above. In Prism Launcher, add this as the instance's pre-launch command (with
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
