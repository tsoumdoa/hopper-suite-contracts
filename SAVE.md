# Save and reopen

One Save action should persist the current definition and automatic wire styles without leaving an unsaved marker. A clean UI is meaningful only when the file really matches the document. This is a target behavior. Run these checks on the actual candidate builds.

## Happy path

1. Open a saved copy with HopperWire Auto on. Move a component across a wire threshold, then save once without pressing Refresh.
2. Wait until the application is idle. Compare the live wire styles and managed input state with the file. Expect no unsaved marker and no second user prompt.
3. Reopen the file. Expect the same styles and a clean definition. Repeat with Save As and HopperCode. Verify the original file remains unchanged for Save As.
4. Repeat without changing any wires. No wire-specific follow-up write should occur. With Auto off, saving must never trigger an automatic wire write.

## Failure boundaries

- Prefer updating before the original serialization. If the host requires a second write, allow at most one for that save and only for wire changes. Opening a file is never permission to overwrite it.
- Switch documents, edit, undo, redo, start an agent transaction, lock or remove the controller, or replace the destination between writes. Do not silently include unrelated changes or redirect to the new active document.
- Test an unwritable destination, a cancelled dialog and a serializer failure. Preserve real unsaved state, report the failure and stop. Do not clear the modified flag to quiet a prompt.
- Test immediate close after Save. Record any missed wire update separately from loss of user edits.
- Include an old definition with stale wire styles. Record whether opening alone changes the file, the modified flag or the UI. It should never silently overwrite a file on open.

Count completed document saves separately from filesystem events. Record the host build, plugin revisions, command, destination identity, dirty state before and after, and reopened result. A blocked or skipped check is not a pass.
