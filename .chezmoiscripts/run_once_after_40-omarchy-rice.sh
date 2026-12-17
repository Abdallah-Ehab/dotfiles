#!/bin/bash
# Omarchy side of the rice: theme, JRPG menu plugin, shell restart. Runs once per machine.
command -v omarchy &>/dev/null || { echo "rice: Omarchy not found, skipping theme and menu"; exit 0; }
echo "rice: applying Berserktheme and the JRPG menu"
omarchy theme set Berserktheme || true
omarchy plugin disable omarchy.menu || true
omarchy plugin enable abdallahehab.menu || true
omarchy restart shell || true
