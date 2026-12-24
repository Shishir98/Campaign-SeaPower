---
name: sea-power-terrain-placement
description: Place and verify Sea Power naval routes, patrol loops, deployment rectangles, AWACS orbits, and coastal land units against low-resolution and high-resolution terrain rasters. Use when adjusting coordinates, waypoints, Zone_Deployment, or fixing terrain clearance errors in validate_pacific_shield.py.
---

# Sea Power Terrain Placement

## Clearance & Geometry Rules

The 2025 validator currently checks start-band distances rather than both terrain rasters. After play areas are confirmed in-game, coordinates in mission `.ini` files must still satisfy both terrain rasters:

- **Low-resolution raster (`0.05°` `lowres.raw`):**
  - Surface starts, routes, and patrol loops (sampled every `0.25 NM`): >= `10 NM` from land-cell centers, >= `50 m` water depth.
  - Surface `Zone_Deployment`: >= `10 NM` shore clearance, >= `35 m` water depth.
- **High-resolution tiles (`0.5 NM` `.lz4`):**
  - Surface starts and routes: >= `6 NM` shore clearance, >= `40 m` water depth.
  - Player fleet anchor (`Taskforce1Vessel1`): >= `10 NM` shore clearance.
- **Deployment & standoff bands:**
  - Surface deployment rectangle: `32–40 NM` per side.
  - Submarine deployment rectangle (`Zone_SubmarineDeployment`): `1,000 NM` per side, centered on the map.
  - Hostile submarines: `40–60 NM` from the nearest surface-deployment rectangle edge.
  - Hostile coastal land units: >= `100 NM` from the deployment zone; SA-8 point-defence proxies within `5.4 NM` of their protected coastal radars/launchers.
  - KJ-100A AWACS: inbound transit `95–260 NM`, rear patrol loop `95–185 NM` at `7,500–14,000 ft`, beyond shipboard fire-control radar horizon and under a rear surface or coastal SAM umbrella.

## Adjustment Workflow

1. Run `python validate_pacific_shield.py` to locate any terrain, depth, heading-mismatch (> `25°`), or standoff errors.
2. Adjust `RelativePositionInNM`, `Waypoints`, `Heading`, or `Zone_Deployment` `GeoPoint`/`WidthNm`/`HeightNm` in the mission `.ini`.
3. If moving coastal units, keep `COASTAL_DEFENSE_EXPECTATIONS` in `validate_pacific_shield.py` and the table in `Documents/Campaign-Design.md` synchronized.
4. Re-run `python validate_pacific_shield.py` and `python -m unittest discover -s tests -v` until all terrain and geometry checks pass.
