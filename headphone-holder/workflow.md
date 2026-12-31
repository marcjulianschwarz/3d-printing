# Workflow: phone scan to printed part

## 1. Scan

- App: Scaniverse (free, processes on the phone). Polycam in Photo mode is the alternative when the scan has holes.
- Export as OBJ. ScanRuler reads OBJ, STL, PLY and 3MF, not USDZ, GLB, FBX or LAS.
- Make shiny or black surfaces matte with scanning spray or dry shampoo.
- Put the object on a patterned surface with even light. A cutting mat with a grid also gives a scale check.
- Go round twice, low and high. Capture the surfaces that the new part touches.
- To capture the underside, put the object on sticks. Not necessary when the part only touches the top.
- AirDrop the zip to the Mac. Unpack it into one folder.

## 2. ScanRuler with an agent

- ScanRuler: <https://scanruler.com/>. The MCP server is added to Claude Code at user scope:
  `claude mcp add --scope user scanruler -- npx -y scanruler-mcp@latest`
- Restart Claude Code after you add it. Then ask the agent to connect. Allow the browser access to apps on this device.
- What the agent reads (measurements, screenshots) goes to the model provider. The scan file stays on the computer.

## 3. In ScanRuler

1. Open the scan with its units. Scaniverse exports in metres.
2. Check the size against a known length (the mat grid, a ruler). Scale the scan if it is off.
3. Fix problems in Mesh Tools only where the measurement needs it (here: flip normals).
4. Measure only the values the new part needs. A section and a circle fit gave the band radius. A height map gave the band width and thickness.
5. Model the part in Reverse engineer with named parameters. Check it with the body check. Place it on the scan to check the fit.
6. Export in print orientation as 3MF. Save the project.

## 4. Print

See [print-settings.md](print-settings.md).
