---
name: bmkg-disaster-intelligence
description: Real-time Indonesian earthquake monitoring and disaster mitigation intelligence using official BMKG TEWS data via MCP.
---

# BMKG Disaster Intelligence Skill

This skill connects your AI agent to the local **BMKG-Disaster-Intelligence** MCP server (`server_mcp.py`) to fetch real-time seismic data directly from the official Indonesian Meteorology, Climatology, and Geophysical Agency (BMKG TEWS) public JSON endpoints without requiring external API keys.

## Buyer Machine Requirements

- **Python:** 3.11 or higher
- **Dependencies:** Install packages listed in `requirements.txt` using `pip install -r requirements.txt`:
  - `mcp>=2.0.0`
  - `httpx>=0.27.0`
  - `pydantic>=2.0.0`
  - `anthropic>=0.40.0` (optional, only needed if running `agent_client.py` standalone)
- **Network Access:** Outbound HTTPS access to `https://bmkg.go.id`

## How to Run the MCP Server

Start the server via standard input/output (stdio) transport using `python server_mcp.py`.
Refer to `mcp-config.template.json` to register this server in your MCP-compatible client configuration.

## Available Tools

1. **`get_latest_earthquake()`**
   - **Parameters:** None
   - **Description:** Retrieves the most recent significant earthquake (Magnitude >= 5.0 or felt/dirasakan) in real time from BMKG (`autogempa.json`).
   - **Returns:** Dictionary containing `sumber`, `tanggal`, `jam`, `magnitudo`, `kedalaman`, `koordinat`, `wilayah`, `potensi` (tsunami potential), and `dirasakan` (MMI intensity).

2. **`get_recent_significant_earthquakes(limit: int = 5)`**
   - **Parameters:** `limit` (integer, clamped between `1` and `10`, default `5`)
   - **Description:** Retrieves a list of recent significant earthquakes from BMKG (`gempaterkini.json`) for regional seismic trend analysis.
   - **Returns:** List of dictionaries containing `tanggal`, `jam`, `magnitudo`, `kedalaman`, `wilayah`, and `potensi`.

## Agent Execution Guidelines

- Always cite `BMKG Resmi (TEWS)` as the data source along with the exact date (`tanggal`), time (`jam`), coordinates, depth, and tsunami potential (`potensi`) returned by the tools.
- Never fabricate or extrapolate seismic measurements beyond the factual JSON fields returned by the tool calls.
