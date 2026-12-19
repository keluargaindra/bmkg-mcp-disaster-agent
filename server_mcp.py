import httpx
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("BMKG-Disaster-Intelligence")

BMKG_GEMPA_URL = "https://data.bmkg.go.id/DataMKG/TEWS/autogempa.json"
BMKG_GEMPA_TERKINI_URL = "https://data.bmkg.go.id/DataMKG/TEWS/gempaterkini.json"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:130.0) Gecko/20100101 Firefox/130.0",
    "Accept": "application/json",
}


@mcp.tool()
async def get_latest_earthquake() -> dict:
    """Mengambil data gempa bumi terbaru (M >= 5.0 atau dirasakan) secara real-time dari BMKG."""
    async with httpx.AsyncClient(timeout=10.0, headers=HEADERS, follow_redirects=True) as client:
        response = await client.get(BMKG_GEMPA_URL)
        response.raise_for_status()
        data = response.json()
        gempa = data.get("Infogempa", {}).get("gempa", {})
        return {
            "sumber": "BMKG Resmi (TEWS)",
            "tanggal": gempa.get("Tanggal"),
            "jam": gempa.get("Jam"),
            "magnitudo": gempa.get("Magnitude"),
            "kedalaman": gempa.get("Kedalaman"),
            "koordinat": gempa.get("Coordinates"),
            "wilayah": gempa.get("Wilayah"),
            "potensi": gempa.get("Potensi"),
            "dirasakan": gempa.get("Dirasakan"),
        }


@mcp.tool()
async def get_recent_significant_earthquakes(limit: int = 5) -> list[dict]:
    """Mengambil daftar beberapa gempa bumi signifikan terakhir untuk analisis tren wilayah."""
    safe_limit = max(1, min(limit, 10))
    async with httpx.AsyncClient(timeout=10.0, headers=HEADERS, follow_redirects=True) as client:
        response = await client.get(BMKG_GEMPA_TERKINI_URL)
        response.raise_for_status()
        data = response.json()
        daftar = data.get("Infogempa", {}).get("gempa", [])[:safe_limit]
        return [
            {
                "tanggal": item.get("Tanggal"),
                "jam": item.get("Jam"),
                "magnitudo": item.get("Magnitude"),
                "kedalaman": item.get("Kedalaman"),
                "wilayah": item.get("Wilayah"),
                "potensi": item.get("Potensi"),
            }
            for item in daftar
        ]


if __name__ == "__main__":
    mcp.run()
