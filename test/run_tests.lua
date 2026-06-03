-- test/run_tests.lua : validates the pure-Lua game logic.
package.path = "./?.lua;" .. package.path

local Rules = require "modules.whot_rules"
local AI    = require "modules.whot_ai"
local Defs  = require "modules.card_defs"

local pass, fail = 0, 0
local function check(name, cond)
    if cond then pass = pass + 1
    else fail = fail + 1; print("  FAIL: " .. name) end
end

-- Deck composition
local deck = Defs.build_deck()
check("deck has 54 cards", #deck == 54)
local whots = 0
for _, c in ipairs(deck) do if c.v == 20 then whots = whots + 1 end end
check("deck has 5 whots", whots == 5)

-- Frame names
check("frame name 1C", Defs.frame_name({v=1,s="C"}) == "1C")
check("frame name 20W", Defs.frame_name({v=20,s="W"}) == "20W")
check("back frame defined", Defs.CARD_SPRITES["BACK_DEFAULT"] ~= nil)

-- Basic matching
local prev = Rules.create_card(5, "C")
check("match by value", Rules.is_basic_match(Rules.create_card(5,"T"), prev, ""))
check("match by shape", Rules.is_basic_match(Rules.create_card(7,"C"), prev, ""))
check("no match", not Rules.is_basic_match(Rules.create_card(7,"T"), prev, ""))
check("whot matches anything", Rules.is_basic_match(Rules.create_card(20,"W"), prev, ""))
check("chosen shape forces shape",
      not Rules.is_basic_match(Rules.create_card(7,"C"), prev, "T"))

-- get_next_action: invalid move
local r = Rules.get_next_action(prev, Rules.create_card(7,"T"), false, "", 0, 0, false)
check("invalid move flagged", not r.valid and r.type == Rules.NextActionType.INVALID_MOVE)

-- Whot -> choose shape
r = Rules.get_next_action(prev, Rules.create_card(20,"W"), false, "", 0, 0, false)
check("whot -> choose shape", r.type == Rules.NextActionType.CHOOSE_SHAPE)

-- Hold On (1) -> play again
r = Rules.get_next_action(prev, Rules.create_card(1,"C"), false, "", 0, 0, false)
check("hold on", r.type == Rules.NextActionType.HOLD_ON)

-- Pick Two (2) transfers a 2-card penalty
r = Rules.get_next_action(prev, Rules.create_card(2,"C"), false, "", 0, 0, false)
check("pick two transfers 2", r.type == Rules.NextActionType.TRANSFER_PENALTY
      and r.next_player_penalty_count == 2)

-- Suspension (8) -> skip
r = Rules.get_next_action(prev, Rules.create_card(8,"C"), false, "", 0, 0, false)
check("suspension -> skip", r.type == Rules.NextActionType.SKIP_TURN)

-- General Market (14)
r = Rules.get_next_action(prev, Rules.create_card(14,"C"), false, "", 0, 0, false)
check("general market", r.type == Rules.NextActionType.GENERAL_MARKET)

-- Penalty defence: must match the pick card's value
local prev2 = Rules.create_card(2, "C") -- a Pick Two on the table, penalty active
r = Rules.get_next_action(prev2, Rules.create_card(2,"T"), true, "", 2, 0, false)
check("defend penalty with matching pick", r.valid
      and r.type == Rules.NextActionType.TRANSFER_PENALTY)
r = Rules.get_next_action(prev2, Rules.create_card(7,"C"), true, "", 2, 0, false)
check("cannot defend penalty with non-pick", not r.valid)

-- AI decision: build a simple state where AI must defend a penalty
local state = {
    game_id = "t1",
    current_card = { v = 2, s = "C" },
    chosen_shape = "",
    active_penalty_count = 2,
    deck_size = 20,
    played_cards = {},
    players = {
        ai     = { hand = { {v=2,s="T"}, {v=7,s="R"}, {v=13,s="S"} } },
        player = { hand = { {v=1,s="C"}, {v=5,s="C"} } },
    },
}
local dec = AI.get_ai_decision(state, "ai")
check("AI defends penalty with pick-two",
      dec.decision.cardToPlay ~= nil and dec.decision.cardToPlay.v == 2)

-- AI chooses a shape after a Whot
local state2 = {
    game_id = "t2",
    current_card = { v = 7, s = "C" },
    chosen_shape = "",
    active_penalty_count = 0,
    deck_size = 20,
    played_cards = {},
    players = {
        ai     = { hand = { {v=20,s="W"}, {v=3,s="T"}, {v=4,s="T"}, {v=11,s="T"} } },
        player = { hand = { {v=1,s="C"} } },  -- opponent near finish -> unleash whot
    },
}
local dec2 = AI.get_ai_decision(state2, "ai")
check("AI plays whot when opponent is low and picks a shape",
      dec2.decision.cardToPlay ~= nil and dec2.decision.cardToPlay.v == 20
      and dec2.selectedShape ~= "")

-- AI draws when nothing is playable
local state3 = {
    game_id = "t3",
    current_card = { v = 7, s = "C" },
    chosen_shape = "",
    active_penalty_count = 0,
    deck_size = 20, played_cards = {},
    players = {
        ai     = { hand = { {v=3,s="T"}, {v=13,s="S"} } },  -- neither matches 7C
        player = { hand = { {v=1,s="C"}, {v=5,s="C"} } },
    },
}
local dec3 = AI.get_ai_decision(state3, "ai")
check("AI draws with no playable card", dec3.decision.shouldDraw == true)

-- Hand points
check("hand points counts whot as 20",
      AI.calculate_hand_points({ {v=20,s="W"}, {v=5,s="C"} }) == 25)

print(string.format("\n%d passed, %d failed", pass, fail))
os.exit(fail == 0 and 0 or 1)
