// KubeJS server script: per-player "reduced debug info" (hides F3 coordinates).
// Put in kubejs/server_scripts/. Untested sketch for KubeJS on NeoForge 1.21.1.
//
// Opt a player in:   /tag <player> add cc_navigation
// Opt a player out:  /tag <player> remove cc_navigation
// Leave /gamerule reducedDebugInfo at false, or the server overrides everyone.

const ClientboundEntityEventPacket = Java.loadClass('net.minecraft.network.protocol.game.ClientboundEntityEventPacket')

const TAG = 'cc_navigation'
const REDUCED_ON = 22  // vanilla entity event: reduced debug info on
const REDUCED_OFF = 23 // vanilla entity event: reduced debug info off

function applyDebugSetting(player) {
  const status = player.tags.contains(TAG) ? REDUCED_ON : REDUCED_OFF
  player.connection.send(new ClientboundEntityEventPacket(player, status))
}

PlayerEvents.loggedIn(event => applyDebugSetting(event.player))
PlayerEvents.respawned(event => applyDebugSetting(event.player))

// Re-send every 5 seconds to cover dimension changes and /tag changes.
PlayerEvents.tick(event => {
  if (event.player.age % 100 === 0) applyDebugSetting(event.player)
})
