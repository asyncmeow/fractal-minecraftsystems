"""Build the fractalmc:fractal_mining Delvefold ore profile.

Flat terrain (overridden in kubejs/data/delvefold/dimension): bedrock -64, end stone -63..0,
netherrack 1..64, deepslate 65..128, stone 129..188, dirt 189..191, grass 192.
Cavern/Wild keep Delvefold's own vanilla-like terrain, so every overworld rule is emitted twice:
native heights for cavern/wild, and remapped heights for flat.
"""
import copy, json, sys

base = json.load(open(sys.argv[1])); out = sys.argv[2]
STONE, DEEP = 'minecraft:stone_ore_replaceables', 'minecraft:deepslate_ore_replaceables'
NETHER, END = 'c:netherracks', 'c:end_stones'
OW_MODES, FLAT = ["cavern", "wild"], ["flat"]

def ow_y(y):
    """Delvefold's original Flat (deepslate -63..-1, stone 0..76, air above) -> new overworld layers."""
    if y < 0: return max(65, y + 129)
    if y <= 76: return 129 + round(y * 59 / 76)
    return min(319, 189 + (y - 77))
def nether_y(y): return 1 + round(max(0, min(y, 128)) * 63 / 128)
def end_y(y):    return -63 + round(max(0, min(y, 128)) * 63 / 128)

def tgt(block, replace): return {"block": block, "block_tag": "", "state": {}, "replace_tag": replace, "weight": 1}
def pair(stone, deep): return [tgt(stone, STONE), tgt(deep, DEEP)]
def band(id, size, att, lo, hi, dist='uniform', peak=None, air=0.0):
    return {"id": id, "vein_size": size, "attempts_per_chunk": float(att), "distribution": dist, "min_y": lo, "max_y": hi,
            "peak_y": peak, "plateau_min_y": None, "plateau_max_y": None, "discard_on_air_exposure": float(air),
            "placement": "vein", "province": None}
def tri(id, size, att, lo, hi, peak, air=0.0): return band(id, size, att, lo, hi, 'triangle', peak, air)
def remap(bands, f):
    out = []
    for b in bands:
        b = copy.deepcopy(b); b["min_y"], b["max_y"] = f(b["min_y"]), f(b["max_y"])
        if b["max_y"] <= b["min_y"]: b["max_y"] = b["min_y"] + 1
        if b["peak_y"] is not None: b["peak_y"] = max(b["min_y"], min(b["max_y"], f(b["peak_y"])))
        out.append(b)
    return out
def rule(id, targets, bands, modes, required=False):
    return {"id": id, "enabled": True, "required": required, "terrain_modes": modes, "targets": targets,
            "biomes": {"include": ["#delvefold:mining_biomes"], "exclude": []}, "bands": bands}

R = []
def overworld(id, targets, bands, required=False):
    R.append(rule(id, targets, bands, OW_MODES, required))
    R.append(rule(id + "_flat", targets, remap(bands, ow_y), FLAT, required))
def nether(id, targets, bands): R.append(rule(id, targets, remap(bands, nether_y), FLAT))
def end(id, targets, bands):    R.append(rule(id, targets, remap(bands, end_y), FLAT))

# Delvefold's vanilla rules, unchanged apart from height remapping on Flat
for r in base["rules"]:
    overworld(r["id"], r["targets"], r["bands"], r["required"])

# Overworld modded ores (native overworld heights; shared materials use Almost Unified's preferred mod)
overworld("create_zinc", pair("create:zinc_ore", "create:deepslate_zinc_ore"), [band("main", 12, 8, -63, 70)])
overworld("immersiveengineering_aluminum", pair("immersiveengineering:ore_aluminum", "immersiveengineering:deepslate_ore_aluminum"), [tri("main", 6, 8, 40, 85, 62)])
overworld("immersiveengineering_lead", pair("immersiveengineering:ore_lead", "immersiveengineering:deepslate_ore_lead"), [tri("main", 8, 4, -32, 40, 4)])
overworld("immersiveengineering_silver", pair("immersiveengineering:ore_silver", "immersiveengineering:deepslate_ore_silver"), [tri("main", 9, 4, -48, 32, -8)])
overworld("immersiveengineering_nickel", pair("immersiveengineering:ore_nickel", "immersiveengineering:deepslate_ore_nickel"), [band("main", 8, 3, -64, 24)])
overworld("immersiveengineering_uranium", pair("immersiveengineering:ore_uranium", "immersiveengineering:deepslate_ore_uranium"), [tri("main", 4, 2, -64, -16, -40, air=0.5)])
overworld("mekanism_tin", pair("mekanism:tin_ore", "mekanism:deepslate_tin_ore"), [tri("small", 4, 14, -20, 94, 37), tri("large", 9, 12, -32, 72, 20)])
overworld("mekanism_osmium", pair("mekanism:osmium_ore", "mekanism:deepslate_osmium_ore"), [tri("middle", 9, 6, -32, 56, 12), band("small", 4, 8, -64, 64)])
overworld("mekanism_fluorite", pair("mekanism:fluorite_ore", "mekanism:deepslate_fluorite_ore"), [band("normal", 5, 5, -64, 23), band("buried", 13, 3, -64, 4, air=1.0)])
overworld("modern_industrialization_platinum", [tgt("modern_industrialization:platinum_ore", STONE), tgt("oritech:deepslate_platinum_ore", DEEP)], [tri("main", 5, 5, -60, 20, -20, air=0.3)])
overworld("modern_industrialization_tungsten", pair("modern_industrialization:tungsten_ore", "modern_industrialization:deepslate_tungsten_ore"), [band("main", 5, 6, -64, -44)])
overworld("modern_industrialization_antimony", pair("modern_industrialization:antimony_ore", "modern_industrialization:deepslate_antimony_ore"), [band("main", 5, 20, -64, 0)])
overworld("modern_industrialization_bauxite", pair("modern_industrialization:bauxite_ore", "modern_industrialization:deepslate_bauxite_ore"), [band("main", 7, 24, -64, -32)])
overworld("modern_industrialization_lignite_coal", pair("modern_industrialization:lignite_coal_ore", "modern_industrialization:deepslate_lignite_coal_ore"), [band("main", 17, 25, -64, 192)])
overworld("modern_industrialization_monazite", pair("modern_industrialization:monazite_ore", "modern_industrialization:deepslate_monazite_ore"), [band("main", 3, 2, -64, -40)])
overworld("modern_industrialization_salt", pair("modern_industrialization:salt_ore", "modern_industrialization:deepslate_salt_ore"), [band("main", 6, 6, -64, 0)])
overworld("create_new_age_thorium", [tgt("create_new_age:thorium_ore", STONE)], [band("main", 16, 2, 20, 120, air=0.4)])
overworld("create_new_age_magnetite", [tgt("create_new_age:magnetite_block", STONE)], [band("main", 4, 15, -20, 60, air=0.4)])
overworld("powah_uraninite", pair("powah:uraninite_ore", "powah:deepslate_uraninite_ore"), [band("main", 4, 6, -64, -44)])
overworld("powah_uraninite_poor", pair("powah:uraninite_ore_poor", "powah:deepslate_uraninite_ore_poor"), [band("main", 5, 8, -64, 0)])
overworld("powah_uraninite_dense", pair("powah:uraninite_ore_dense", "powah:deepslate_uraninite_ore_dense"), [band("main", 3, 3, -63, -56)])
overworld("bigreactors_yellorite", pair("bigreactors:yellorite_ore", "bigreactors:deepslate_yellorite_ore"), [band("main", 9, 5, -49, 32)])
overworld("tfmg_lithium", pair("tfmg:lithium_ore", "tfmg:deepslate_lithium_ore"), [band("main", 7, 3, -63, -5)])
overworld("mysticalagriculture_inferium", pair("mysticalagriculture:inferium_ore", "mysticalagriculture:deepslate_inferium_ore"), [band("main", 8, 16, -32, 64)])
overworld("mysticalagriculture_prosperity", pair("mysticalagriculture:prosperity_ore", "mysticalagriculture:deepslate_prosperity_ore"), [band("main", 8, 12, -60, 24)])
overworld("draconicevolution_draconium", pair("draconicevolution:overworld_draconium_ore", "draconicevolution:deepslate_draconium_ore"), [band("deep", 8, 0.1, -64, -48)])
# Forgeweave Track B overworld ores (single host block each, as in Forgeweave's own features)
overworld("forgeweave_hardcinder", [tgt("forgeweave:hardcinder_ore", DEEP)], [band("main", 4, 4, -48, 16)])
overworld("forgeweave_voltcinder", [tgt("forgeweave:voltcinder_ore", DEEP)], [band("main", 4, 2, -64, -48)])
overworld("forgeweave_resonite", [tgt("forgeweave:resonite_ore", DEEP)], [band("main", 4, 3, -64, -16)])
overworld("forgeweave_starfall_stone", [tgt("forgeweave:starfall_stone_ore", STONE)], [band("main", 3, 2, 62, 90)])

# Cavern/Wild have no nether or end layers: place those materials in stone/deepslate there
R.append(rule("minecraft_nether_quartz", [tgt("minecraft:nether_quartz_ore", STONE)], [band("main", 14, 16, 0, 76)], OW_MODES))
R.append(rule("minecraft_ancient_debris", [tgt("minecraft:ancient_debris", DEEP)], [tri("large", 3, 1, -64, -32, -48, air=1.0), band("small", 2, 1, -64, -1, air=1.0)], OW_MODES))
R.append(rule("bigreactors_anglesite", [tgt("bigreactors:anglesite_ore", STONE)], [band("main", 9, 4, 0, 76)], OW_MODES))

# Flat: nether layer (native nether heights, scaled into netherrack 1..64)
nether("minecraft_nether_quartz_flat", [tgt("minecraft:nether_quartz_ore", NETHER)], [band("main", 14, 16, 10, 117)])
nether("minecraft_ancient_debris_flat", [tgt("minecraft:ancient_debris", NETHER)], [tri("large", 3, 1, 8, 24, 16, air=1.0), band("small", 2, 1, 8, 119, air=1.0)])
nether("draconicevolution_nether_draconium_flat", [tgt("draconicevolution:nether_draconium_ore", NETHER)], [band("main", 32, 1 / 30, 4, 16)])
nether("createmetallurgy_wolframite_flat", [tgt("createmetallurgy:wolframite_ore", NETHER)], [band("main", 9, 7, 0, 60)])
nether("bigreactors_benitoite_flat", [tgt("bigreactors:benitoite_ore", NETHER)], [band("main", 9, 10, 3, 126)])
nether("occultism_iesnium_flat", [tgt("occultism:iesnium_ore_natural", NETHER)], [tri("main", 3, 3, 0, 128, 64)])
nether("mysticalagradditions_nether_inferium_flat", [tgt("mysticalagradditions:nether_inferium_ore", NETHER)], [band("main", 8, 16, 10, 100)])
nether("mysticalagradditions_nether_prosperity_flat", [tgt("mysticalagradditions:nether_prosperity_ore", NETHER)], [band("main", 8, 12, 10, 100)])
# Forgeweave: cobalt/ardite are two features of (rate+1)//2 veins each (rate 20 by default); the rest are fixed counts
nether("forgeweave_cobalt_flat", [tgt("forgeweave:cobalt_ore", NETHER)], [band("main", 5, 10, 0, 127), band("band", 5, 10, 32, 95)])
nether("forgeweave_ardite_flat", [tgt("forgeweave:ardite_ore", NETHER)], [band("main", 5, 10, 0, 127), band("band", 5, 10, 32, 95)])
nether("forgeweave_brimspar_flat", [tgt("forgeweave:brimspar_ore", NETHER)], [band("main", 4, 3, 0, 127)])
nether("forgeweave_fulmenite_flat", [tgt("forgeweave:fulmenite_ore", NETHER)], [band("main", 5, 6, 10, 108)])
nether("forgeweave_murkiron_flat", [tgt("forgeweave:murkiron_ore", NETHER)], [band("main", 4, 3, 8, 64)])
nether("forgeweave_warspar_flat", [tgt("forgeweave:warspar_ore", NETHER)], [band("main", 4, 2, 0, 120)])

# Flat: end layer (native end heights, scaled into end stone -63..0)
end("draconicevolution_end_draconium_flat", [tgt("draconicevolution:end_draconium_ore", END)], [band("main", 8, 3, 0, 70)])
end("bigreactors_anglesite_flat", [tgt("bigreactors:anglesite_ore", END)], [band("main", 9, 10, 5, 128)])
end("oritech_end_platinum_flat", [tgt("oritech:endstone_platinum_ore", END)], [band("main", 5, 10, 0, 128, air=0.3)])
end("mysticalagradditions_end_inferium_flat", [tgt("mysticalagradditions:end_inferium_ore", END)], [band("main", 8, 16, 10, 100)])
end("mysticalagradditions_end_prosperity_flat", [tgt("mysticalagradditions:end_prosperity_ore", END)], [band("main", 8, 12, 10, 100)])
end("forgeweave_duskspar_flat", [tgt("forgeweave:duskspar_ore", END)], [band("main", 4, 3, 32, 56)])
end("forgeweave_nightshale_flat", [tgt("forgeweave:nightshale_ore", END)], [band("main", 4, 3, 44, 72)])
end("forgeweave_hollowstone_flat", [tgt("forgeweave:hollowstone_ore", END)], [band("main", 4, 2, 0, 96)])
end("forgeweave_voidglass_flat", [tgt("forgeweave:voidglass_ore", END)], [band("main", 3, 1, 0, 128)])

doc = {"schema_version": base["schema_version"], "revision": 0, "profile": "fractal_mining", "rules": R}
json.dump(doc, open(out, 'w'), indent=2); open(out, 'a').write('\n')
print(len(R), 'rules')
