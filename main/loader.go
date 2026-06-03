components {
  id: "loader"
  component: "/main/loader.script"
}
embedded_components {
  id: "lobbyproxy"
  type: "collectionproxy"
  data: "collection: \"/lobby/lobby.collection\"\n"
  "exclude: false\n"
  ""
}
embedded_components {
  id: "gameproxy"
  type: "collectionproxy"
  data: "collection: \"/game/game.collection\"\n"
  "exclude: false\n"
  ""
}
