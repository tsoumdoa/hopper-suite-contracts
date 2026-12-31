# Grasshopper suite acceptance checks

Use a disposable saved definition and two Rhino documents. Record Rhino build, operating system, runtime, plugin versions and anonymized document IDs. Keep an original copy of every fixture. Run focus and licensed tests serially on the same machine.

## Which combinations to run

- For each candidate, run it alone first. No peer should have to be installed for ordinary use.
- Pair the candidate with each relevant released peer, then the oldest supported peer. Exercise both activation orders for input handlers. Include an absent peer and a peer that does not understand the query.
- Run the nine release candidates together. Swap one candidate at a time back to its previous release. Test an upgrade and downgrade on copies of the same fixtures.
- Record compatibility per feature. Example: Group 0.2.2 can load without knowing how to yield GG during drawing. A successful load alone is insufficient.
- Record failed, skipped and untested separately. Windows host results do not establish macOS behavior.

## What to assert

| Fixture | Actions | Observable result |
|---|---|---|
| Draft and shortcuts | Start a polyline, pause between points, press and hold F or G, end draft, release. Repeat with a text field, Escape, undo, focus loss, tab switch and Draw unload. | No layout, grouping, hint or delayed second tap when the peer supports coordination. First fresh FF and GG work after exit. |
| Layout and membership | Format a clean document with nested, empty and locked groups, wide Panel+ and loose and grouped annotations. Drag once, refresh, undo, redo, close and reopen. | Expected membership IDs, panel size, grips and connections persist. A real layout change prompts save. No-op formatting stays clean. Record loose-frame overlap separately. |
| One save | Move through Code, save with Auto on and no manual refresh. Repeat with Auto off, a native save, a tab switch, undo and a failed serializer. Inspect write count, target path and reopened object IDs. | Check the [save contract](SAVE.md). Edits remain recoverable on failure. No other document changes. A no-op move stays clean. |
| Cards | Put a Conduit+ card over a panel. Open a menu, scroll, right-click, recompute while held, release outside and switch tabs. Repeat during drawing. | Each gesture reaches at most one owner. No click-through, double menu, stale focus or stuck capture. |
| Model writes | Queue Ditto review writes during solve, switch model and unload the definition. Run a second write after a failed first write. | No late write to the wrong target. A failed write does not discard independent queued work. Compare user data after Merge and reopen. |
| Viewports | Enable isolation before and after cards. Capture with Code at native size, twice size and a different aspect ratio. Repeat raster and direct rendering. Bake M2D+ with another model active. | Both cards fully visible where expected. No unintended overlays in projections. No wrong-model bake or bounds. Inspect unlit displays separately. |
| Workers | Exit an idle worker, request another drawing, clear View, cancel, switch model and shut down. | Worker replaced, stale frames removed, no result in another model, no leftover worker. |

## Evidence to keep per run

Record the commit or package digest, peer versions, activation order, fixture revision, expected result, actual result and a log or screenshot. If a host cannot start or a bitmap is unavailable, report the check as blocked. Do not count a missing image or a stale binary as a pass.
