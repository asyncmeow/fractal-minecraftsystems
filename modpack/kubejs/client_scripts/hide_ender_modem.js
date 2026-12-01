// Hide the ender modem from JEI/EMI; its recipes are removed in server_scripts/remove_ender_modem.js.
RecipeViewerEvents.removeEntries('item', event => {
  event.remove('computercraft:wireless_modem_advanced')
})
