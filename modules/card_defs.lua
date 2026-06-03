--------------------------------------------------------------------
-- card_defs.lua
-- Deck composition + sprite-sheet grid mapping, ported from Card.gd.
--
-- The atlas (assets/cards.atlas) contains one animation per card,
-- named exactly "<value><shape>" e.g. "1C", "20W", plus "BACK_DEFAULT".
-- card.script plays these animations by name via sprite.play_flipbook.
--------------------------------------------------------------------

local M = {}

-- Original sheet geometry (kept for the slicer tool in /tools)
M.SHEET_WIDTH  = 2048.0
M.SHEET_HEIGHT = 1024.0
M.COLUMNS      = 11
M.ROWS         = 5

-- Grid position of each card on the 11x5 whot sheet (row, col), 0-indexed.
-- Mirrors CARD_SPRITES in Card.gd. Used by tools/slice_cards.py.
M.CARD_SPRITES = {
    -- Circle (C)
    ["1C"]={row=0,col=0}, ["2C"]={row=0,col=1}, ["3C"]={row=0,col=2},
    ["4C"]={row=0,col=3}, ["5C"]={row=0,col=4}, ["7C"]={row=0,col=5},
    ["8C"]={row=0,col=6}, ["10C"]={row=0,col=7}, ["11C"]={row=0,col=8},
    ["12C"]={row=0,col=9}, ["13C"]={row=0,col=10}, ["14C"]={row=1,col=0},
    -- Triangle (T)
    ["1T"]={row=1,col=1}, ["2T"]={row=1,col=2}, ["3T"]={row=1,col=3},
    ["4T"]={row=1,col=4}, ["5T"]={row=1,col=5}, ["7T"]={row=1,col=6},
    ["8T"]={row=1,col=7}, ["10T"]={row=1,col=8}, ["11T"]={row=1,col=9},
    ["12T"]={row=1,col=10}, ["13T"]={row=2,col=0}, ["14T"]={row=2,col=1},
    -- Square (S)
    ["1S"]={row=2,col=2}, ["2S"]={row=2,col=3}, ["3S"]={row=2,col=4},
    ["5S"]={row=2,col=5}, ["7S"]={row=2,col=6}, ["10S"]={row=2,col=7},
    ["11S"]={row=2,col=8}, ["13S"]={row=2,col=9}, ["14S"]={row=2,col=10},
    -- Cross (X)
    ["1X"]={row=3,col=0}, ["2X"]={row=3,col=1}, ["3X"]={row=3,col=2},
    ["5X"]={row=3,col=3}, ["7X"]={row=3,col=4}, ["10X"]={row=3,col=5},
    ["11X"]={row=3,col=6}, ["13X"]={row=3,col=7}, ["14X"]={row=3,col=8},
    -- Star (R)
    ["1R"]={row=3,col=9}, ["2R"]={row=3,col=10}, ["3R"]={row=4,col=0},
    ["4R"]={row=4,col=1}, ["5R"]={row=4,col=2}, ["7R"]={row=4,col=3},
    ["8R"]={row=4,col=4},
    -- Whot (W)
    ["20W"]={row=4,col=5},
    -- Back
    ["BACK_DEFAULT"]={row=4,col=10},
}

M.BACK_FRAME = "BACK_DEFAULT"

-- Frame/animation name for a given card table { v, s }
function M.frame_name(card)
    return tostring(card.v) .. tostring(card.s)
end

-- Standard Whot deck composition (mirrors _initialize_and_deal in Game.gd)
function M.build_deck()
    local deck = {}
    local function add(values, shape)
        for _, v in ipairs(values) do table.insert(deck, { v = v, s = shape }) end
    end
    add({1,2,3,4,5,7,8,10,11,12,13,14}, "C") -- Circles
    add({1,2,3,4,5,7,8,10,11,12,13,14}, "T") -- Triangles
    add({1,2,3,5,7,10,11,13,14},        "S") -- Squares
    add({1,2,3,5,7,10,11,13,14},        "X") -- Crosses
    add({1,2,3,4,5,7,8},                "R") -- Stars
    for _ = 1, 5 do table.insert(deck, { v = 20, s = "W" }) end -- Whots
    return deck
end

-- Friendly shape name (mirrors _get_shape_name in Game.gd)
function M.shape_name(s)
    if s == "C" then return "Circles"
    elseif s == "T" then return "Triangles"
    elseif s == "S" then return "Squares"
    elseif s == "X" then return "Crosses"
    elseif s == "R" then return "Stars"
    elseif s == "W" then return "Whot" end
    return s
end

-- Friendly card name (mirrors _get_card_name in Game.gd)
function M.card_name(card)
    local v, s = card.v, card.s
    if v == 20 or s == "W" then return "Whot! (20)" end
    return tostring(v) .. " of " .. M.shape_name(s)
end

return M
