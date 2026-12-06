// Mob-free route to blaze powder, blaze rods and Create blaze burners.
//
// 1. Crushing wheels turn magma blocks into blaze powder.
// 2. The pack's existing recipes press blaze powder into blaze rods: IE metal press (rod mold),
//    Oritech assembler, Diesel Generators compression molding.
// 3. A Mystical Agriculture soul extractor turns blaze rods into blaze souls: 0.5 per rod,
//    so 20 rods fill a soul jar.
// 4. On a Mystical Agriculture infusion altar, a full blaze soul jar plus blaze powder fills an empty blaze burner.
//    The same soul jars also craft blaze seeds, whose essence makes more rods.
ServerEvents.recipes(event => {
  event.custom({
    type: 'create:crushing',
    ingredients: [{ item: 'minecraft:magma_block' }],
    processing_time: 250,
    results: [
      { id: 'minecraft:blaze_powder' },
      { id: 'minecraft:blaze_powder', chance: 0.5 }
    ]
  }).id('fractalmc:crushing/blaze_powder_from_magma_block')

  const blazePowder = { item: 'minecraft:blaze_powder' }
  event.custom({
    type: 'mysticalagriculture:infusion',
    input: { item: 'create:empty_blaze_burner' },
    ingredients: [
      // A soul jar full of blaze souls: the same ingredient Mystical Agriculture uses for blaze seeds
      { type: 'mysticalagriculture:crop_component', component: 'material', crop: 'mysticalagriculture:blaze' },
      blazePowder, blazePowder, blazePowder
    ],
    result: { id: 'create:blaze_burner', count: 1 }
  }).id('fractalmc:infusion/blaze_burner')
})
