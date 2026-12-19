import asyncio
from server_mcp import get_latest_earthquake, get_recent_significant_earthquakes

def test_bmkg_latest_earthquake():
    result = asyncio.run(get_latest_earthquake())
    assert isinstance(result, dict)
    assert result.get("sumber") == "BMKG Resmi (TEWS)"
    assert "magnitudo" in result
    assert "wilayah" in result

def test_bmkg_recent_earthquakes():
    results = asyncio.run(get_recent_significant_earthquakes(limit=3))
    assert isinstance(results, list)
    assert len(results) == 3
