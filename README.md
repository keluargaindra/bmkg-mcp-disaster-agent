# BMKG Autonomous Disaster Alert & Mitigation Agent (MCP + Claude API)

Agen AI berbasis **Model Context Protocol (MCP v2.x)** dan **Anthropic Claude API** yang menghubungkan model bahasa besar (LLM) secara *real-time* ke sistem peringatan dini gempa bumi resmi **BMKG (TEWS)** untuk menghasilkan analisis dampak dan panduan mitigasi darurat terstandar.

## Arsitektur Sistem

```mermaid
flowchart LR
    User[User / Operator] -->|Query Mitigasi| Agent[Claude API Client]
    Agent -->|Stdio / JSON-RPC| MCP[BMKG MCP Server v2]
    MCP -->|HTTPS GET JSON| BMKG[(API Terbuka BMKG TEWS)]
    BMKG -->|Data Seismik Real-Time| MCP
    MCP -->|Grounded Context| Agent
    Agent -->|Laporan + SOP BNPB| User
```

## Fitur Teknis Utama
- **Model Context Protocol (MCP v2.4+):** Memisahkan lapisan akses data eksternal (`server_mcp.py`) dari lapisan penalaran AI (`agent_client.py`) menggunakan `MCPServer`.
- **Guardrails Anti-Halusinasi & Prompt Injection:** Membatasi LLM agar hanya menyusun laporan berdasarkan data faktual yang dikembalikan oleh *tools* resmi BMKG.
- **Prompt Caching (`ephemeral`):** Mengoptimalkan biaya token berulang pada instruksi SOP sistem.
- **Production Telemetry:** Mencatat latensi eksekusi *end-to-end* serta jumlah token masuk/keluar pada setiap pemanggilan agen.
- **Container-Ready:** Dilengkapi `Dockerfile` untuk kemudahan *deployment* di lingkungan *cloud* atau orkestrasi kontainer.

## Cara Menjalankan Lokal

```bash
# 1. Buat dan aktifkan virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Instal dependensi
pip install -r requirements.txt

# 3. Jalankan pengujian MCP Server (tanpa API Key)
python -c "import asyncio; from server_mcp import get_latest_earthquake; print(asyncio.run(get_latest_earthquake()))"

# 4. Jalankan Agen Claude API secara penuh
export ANTHROPIC_API_KEY="sk-ant-api03-..."
python agent_client.py
```
