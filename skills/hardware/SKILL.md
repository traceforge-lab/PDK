---
name: hardware
description: Check electronics, power, pin assignments and component compatibility.
---

# Pisco — hardware

Read the hardware reference and actual schematic before recommending wiring. Never invent GPIO assignments. Check SPI/I2S/I2C buses, boot straps, voltage/current limits, battery protection, charger power-path limitations and servo peak current. Flag unverified parts and propose measurement steps. Do not authorize charging circuitry based on assumptions.

For project facts, read only the relevant section of ${CLAUDE_PLUGIN_ROOT}/references/project.md if available. If unavailable, locate the plugin reference manually. Treat it as a baseline, not verified current firmware. Finish with changes, evidence and unresolved issues.
