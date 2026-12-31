# Proposed Grasshopper compatibility contract

These are proposed guarantees for the [candidate builds](candidates.csv), not a certification of released versions. The Windows message definitions reflect existing code. The release checks below are recommendations. No plugin must install a separate service to use these features.

## Windows canvas messages, version 1

Use the target canvas window handle on the UI thread. Register the literal names at runtime. Never persist the numeric message IDs or send pointers to another plugin's objects.

| Registered name | Sender and payload | Meaning |
|---|---|---|
| Hopper.Grasshopper.CanvasShortcut.DrawingActive.v1 | Consumer sends wParam = 0 and lParam = 0 synchronously | Exactly 1 means a Draw tool, draft or text edit is active on this canvas. Ask before displaying shortcut hints. Any other answer gives no assurance that the peer is present. |
| Hopper.Grasshopper.CanvasShortcut.KeyObserved.v1 | wParam is the virtual key, lParam is the observed Windows key message | A notification, never an instruction to replay a key. An input can be observed more than once. |
| Same KeyObserved.v1, claimed | lParam = 0x10100 (0x10000 OR WM_KEYDOWN), wParam is the key or zero for a pointer claim | Another owner took this input. Drop pending shortcut taps. Do not recursively respond with a claim. |

A consumer without a peer must retain standalone behavior. An unanswered query cannot distinguish an old peer from an absent one. Only advertise peer coordination for tested combinations. Preserve these v1 meanings. A future incompatible change needs a separate name and an explicit fallback. These messages provide no macOS guarantee.

## Behavior shared across features

- One owner handles a gesture from press to release or cancellation. Losing focus, closing a document and disposing a canvas must end pending gestures. A menu or text editor takes precedence over unrelated shortcuts.
- Keep Draw shape identity stable at 96eaac68-5b6c-45a2-a21d-8d20720b58ed. A loose annotation should not be enrolled automatically by Group. Whether a loose frame is a layout obstacle remains an open product decision.
- Layout edits mark a changed definition modified and provide one undo step per user action. A no-op must keep the existing dirty state. Never infer a peer's intent from translated labels. After saving, Undo and Redo of plugin-owned changes must mark the definition modified. Leave unrelated native records alone.
- One user save should leave the intended file in sync and the UI clean. Prefer one write. With Auto on, HopperWire may perform one guarded follow-up to persist wire-only changes. Never recurse or write to a different document. Never clear the dirty flag to disguise unsaved changes. See [save checks](SAVE.md). If a write cannot be verified, return failure and preserve unsaved changes. Queued writes are bound to the document and user intent at request time. Cancel on invalidation instead of redirecting to the newly active model.
- Draw previews only for their owning document and viewport. Restore any graphics state that the host lets you save. Specify expected screenshot and geometry-export content separately. Do not depend on activation order as the sole guarantee of overlay visibility.

## Independent release rule

Pin shared source by immutable revision and verify the local copy offline. Group and Format currently have the same Git blob for CanvasShortcutHook.cs, 8cf774dcac97c4138a058d2103e4ea8cfeaceddd. Use that as an initial reference. Each repo may elect to upgrade independently. Never check a local build against a moving main branch.

Test the candidate alone, with the oldest supported and current relevant peers, and with the suite candidate set. Keep the exact package versions, host build and feature outcomes in a release matrix. Label untested cases explicitly. A breaking change needs migration notes, a rollback fixture and an explicit end to any old guarantee. See [acceptance checks](ACCEPTANCE.md).

## Optional signals inside Grasshopper

- Format records expose a public Guid[] property named HopperLayoutObjectIds on HopperFormat.FormatUndoRecord. Group accepts only those placements when the record arrives. Unrelated pending exits remain eligible for Refresh. With older records Group falls back to action types and geometry, which cannot identify every affected object reliably.
- HopperCode publishes a non-generic WeakReference to the active GH_Document in the current AppDomain under tsoumdoa.hoppercode.active-transaction.v1. It clears the slot on completion, including failure or abandonment. HopperWire checks reference identity before editing and before writing. If the same document has a transaction, skip the pending update. The next explicit save can refresh wires. An absent marker gives no guarantee with older Code builds.
- Neither signal is serialized. Test the pair together and separately. Renaming the record type, property or slot requires a coordinated migration.
