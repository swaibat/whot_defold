components {
  id: "game"
  component: "/game/game.script"
}
components {
  id: "card_factory"
  component: "/card/card.factory"
}
components {
  id: "gui"
  component: "/game/game.gui"
}
embedded_components {
  id: "background"
  type: "sprite"
  data: "default_animation: \"background\"\n"
  "material: \"/builtins/materials/sprite.material\"\n"
  "textures {\n"
  "  sampler: \"texture_sampler\"\n"
  "  texture: \"/assets/main.atlas\"\n"
  "}\n"
  ""
  position { x: 640.0  y: 360.0  z: -0.9 }
  rotation { x: 0.0  y: 0.0  z: 0.0  w: 1.0 }
  scale { x: 1.0  y: 1.0  z: 1.0 }
}
embedded_components {
  id: "logo"
  type: "sprite"
  data: "default_animation: \"logo\"\n"
  "material: \"/builtins/materials/sprite.material\"\n"
  "textures {\n"
  "  sampler: \"texture_sampler\"\n"
  "  texture: \"/assets/main.atlas\"\n"
  "}\n"
  ""
  position {
    x: 640.0
    y: 360.0
    z: -0.8
  }
  scale {
    x: 0.7
    y: 0.7
    z: 1.0
  }
}
embedded_components {
  id: "SoundShuffle"
  type: "sound"
  data: "sound: \"/assets/sounds/shuffling.ogg\"\n"
}
embedded_components {
  id: "SoundDraw"
  type: "sound"
  data: "sound: \"/assets/sounds/draw.ogg\"\n"
}
embedded_components {
  id: "MoveDeck"
  type: "sound"
  data: "sound: \"/assets/sounds/move_deck.ogg\"\n"
}
embedded_components {
  id: "SoundPlay"
  type: "sound"
  data: "sound: \"/assets/sounds/play.ogg\"\n"
}
embedded_components {
  id: "SoundPlay20"
  type: "sound"
  data: "sound: \"/assets/sounds/play20.ogg\"\n"
}
embedded_components {
  id: "SoundPlay50"
  type: "sound"
  data: "sound: \"/assets/sounds/play50.ogg\"\n"
}
embedded_components {
  id: "SoundWinAlt"
  type: "sound"
  data: "sound: \"/assets/sounds/win_alt.ogg\"\n"
}
embedded_components {
  id: "SoundLose"
  type: "sound"
  data: "sound: \"/assets/sounds/lose.ogg\"\n"
}
embedded_components {
  id: "SoundRequestShape"
  type: "sound"
  data: "sound: \"/assets/sounds/request_shape.ogg\"\n"
}