// Draconic Evolution's undying modules revive the wearer on death, which would
// let players get around Solidcore's lives system. Remove every recipe that makes one.

const UNDYING_MODULES = [
  'draconicevolution:item_wyvern_undying',
  'draconicevolution:item_draconic_undying',
  'draconicevolution:item_chaotic_undying',
]

ServerEvents.recipes(event => {
  UNDYING_MODULES.forEach(id => event.remove({ output: id }))
})
