// Remove CC: Tweaked's ender modem (wireless_modem_advanced). Long-range links go through
// Applied Networking's Wired Network P2P tunnel instead.
const ENDER_MODEM = 'computercraft:wireless_modem_advanced'

ServerEvents.recipes(event => {
  event.remove({ output: ENDER_MODEM })
  ;['turtle_normal', 'turtle_advanced', 'pocket_normal', 'pocket_advanced'].forEach(base =>
    event.remove({ id: `computercraft:${base}/${ENDER_MODEM}` })
  )
})
