---
kind: print.part
schema: 1
key: IWM-5
title: Pocket test
status: printed
quantity: 1
material: PLA
---

A test plate of 22.4 × 7 × 2.7 mm with four magnet pockets of 3.2, 3.4, 3.6 and 3.8 mm (model sizes), each open on top with a 0.6 mm back and a 1.2 mm pin hole to push a magnet out, the same stack as the mount plates. The corner notch marks the 3.2 mm end. It is sliced with `xy_offset_layer_0=-0.3` and no hole compensation, on a raft with 2 mm margin (`adhesion_type=raft`, `raft_margin`, `raft_base_margin`, `raft_interface_margin` and `raft_surface_margin` all 2), so the best pocket gives the pocket size for the model, see [[print-settings]].

The first upper parts printed 0.6 to 0.8 mm too large outside, and the 3.2 mm pockets came out at 2 mm.

The version with pockets of 3.0, 3.2 and 3.4 mm and `hole_xy_offset=0.5` gave pockets that were all too loose for the 3 mm magnets.

Result: the 3.2 mm pocket is a good press fit for the 3 mm magnets. The mount parts keep 3.2 mm pockets and use the same raft settings.
