// No prompt is executed. Python supplies only a local settings object and asset list.
const fs = require("node:fs");
const game = require("./engine.js");
const {settings, assets} = JSON.parse(fs.readFileSync(0,"utf8"));
const start = game.scene(settings,assets);
const press = game.input(settings,"pad","Start");
const after = game.update(start, press);
console.log(JSON.stringify({
  menu: start.screen === "menu",
  pad: press === "start",
  playable: after.screen === "playing",
  log: start.log
}));
