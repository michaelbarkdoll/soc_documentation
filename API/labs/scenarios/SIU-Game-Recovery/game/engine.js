// The browser bench and both automated checks use this same game code.
(function () {
  "use strict";
  function boot(settings, assets) {
    if (!assets.includes("title")) return {screen:"blank", log:"Title screen missing."};
    if (settings.glow && !assets.includes("glow"))
      return {screen:"blank", log:"Menu glow failed to load."};
    return {screen:"menu", log:"Menu ready."};
  }

  function input(settings, device, button) {
    if (device === "pad" && settings.input === "keyboard") return "ignored";
    if (button === "Start") return "start";
    if (button === "A") return "hop";
    if (button === "B") return "leap";
    return "ignored";
  }

  function scene(settings, assets) {
    const result = boot(settings, assets);
    return {screen:result.screen, position:0, log:result.log};
  }

  function update(state, event) {
    if (state.screen === "blank" || event === "ignored") return state;
    if (event === "start") return {screen:"playing", position:0, log:"Find the lit pads."};
    if (state.screen !== "playing" || !["hop","leap"].includes(event)) return state;
    const position = state.position + (event === "hop" ? 1 : 2);
    if ([2,5].includes(position)) return {screen:"lost",position,log:"That pad was dark. Press Start to try again."};
    if (position >= 6) return {screen:"won",position:6,log:"Relay complete! Press Start to play again."};
    return {screen:"playing",position,log:"Reached pad " + position + "."};
  }
  const game = {boot, input, scene, update};
  if (typeof module !== "undefined") module.exports = game;
  else window.relay = game;
})();
