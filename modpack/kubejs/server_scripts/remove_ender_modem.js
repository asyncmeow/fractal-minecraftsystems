// Remove CC: Tweaked's ender modem (wireless_modem_advanced). Long-range links go through
// Applied Networking's Wired Network P2P tunnel instead.
const ENDER_MODEM = 'computercraft:wireless_modem_advanced'

ServerEvents.recipes(event => {
  // The item itself, plus any other mod's recipe that makes it.
  event.remove({ output: ENDER_MODEM })
  // CC's recipes that craft the modem onto a turtle or pocket computer. Their output is the
  // upgraded turtle/pocket computer, so they need removing by ID.
  ;['turtle_normal', 'turtle_advanced', 'pocket_normal', 'pocket_advanced'].forEach(base =>
    event.remove({ id: `computercraft:${base}/${ENDER_MODEM}` })
  )
})
