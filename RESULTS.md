# Windows candidate test, 31 December 2026

The [pinned builds](candidates.csv) loaded together in an isolated RhinoCore 8.36.26296.17001 host with a real Grasshopper editor, a Windows message loop and forwarded idle events. All nine loaded without errors. An 18-object definition solved, saved and reopened. These results apply to the candidate revisions. Partial means the joint run did not cover the entire [acceptance matrix](ACCEPTANCE.md).

## Observed with all nine loaded

- Format moved a connected panel from X=2200 to 220. Saving changed the wire from hidden to faint and cleared the unsaved marker. Undo after save restored X=2200 and marked the file modified. After another save, Redo restored X=220 and also marked the file modified.
- Immediately after opening a file, move a group member outside its group and format a different pair. The member stayed in its group until Refresh, then left. The test needed no initial Refresh. In a separate run, saving between membership Undo and Redo confirmed each operation restored the expected member count and dirty marker.
- Direct HopperCode moves and moves committed inside an agent transaction both marked the definition modified on Undo and Redo after a save. The tests invoked the actual operations directly in the editor. Reopening clears Grasshopper undo history, so test replay before closing.
- Starting a transaction immediately after saving and before idle kept the transaction active. Committing it and saving again persisted the expected wire style in both GH and GHX. Replacing the destination between a clean save and idle preserved the replacement byte for byte in both formats. Wire reported the mismatch and left the live changes dirty. The check and write remain separate operations, so simultaneous writers can still race.
- Editing X=2200 to X=1900 before idle kept the newer edit dirty. Reopening restored the saved X=2200. Switching to a different definition during a pending save left that control file unchanged.

## Separate checks and limits

Real Ditto isolation and Conduit cards remained visible in both activation orders in 1900 by 1800 RhinoCore captures. Hiding Ditto removed the wash while retaining the cards. Separate Conduit checks covered resized and 8K captures. At more than 256 MiB of estimated card bitmap memory per overlay, external capture omits the overlay with a warning and the plugin's PNG command refuses the capture.

Remaining checks include full desktop Rhino, unrelated installed plugins, version skew, interactive Bake, unlit M2D face appearance, the HopperCode transport and macOS. The Windows runs do not establish these results. The plugin fixes leave native Grasshopper Undo behavior unchanged. Wire may still miss a style refresh if the file is closed before idle.
