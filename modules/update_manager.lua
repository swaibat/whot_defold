-- update_manager.lua
-- Port note: the original Godot update_manager.gd used the Android-only
-- "InAppUpdateGodot" plugin to drive Google Play in-app updates. Defold has no
-- built-in equivalent; the same behaviour requires a native extension wrapping
-- the Play Core / In-App Update API (added under an /extension folder and built
-- by Defold's cloud builder).
--
-- This module is a safe no-op so the rest of the game runs unchanged on every
-- platform. Wire a real native extension into these functions when needed.

local M = {}

M.available = false  -- flip to true inside a real native-extension build

function M.setup(callbacks)
    M._callbacks = callbacks or {}
    -- no-op: nothing to initialise without the native extension
end

function M.check_for_update()
    -- no-op stub. A real implementation would query the store and, if an update
    -- exists, invoke M._callbacks.on_update_available(...).
    return false
end

function M.start_flexible_update() end
function M.start_immediate_update() end
function M.complete_update() end

return M
