"""
FastMCP server for geo data

This server provides geo data for demonstration purposes.
It calls a geo API to fetch location information
and serves it through the MCP protocol.
"""
# https://nominatim.openstreetmap.org/search?format=json&limit=1&q= 

import httpx
import json
from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("GeoDemo")
api_base = 'https://nominatim.openstreetmap.org'



@mcp.tool()
async def get_coordinates(location: str) -> str:
	"""Get coordinates for a location.
	Args:
		location: Name of the location
	Returns:
		str: JSON string with location data
	"""
	url = f"{api_base}/search?format=json&limit=1&q={location}"
	response = httpx.get(url)
	data = response.json()
	lat = float(data[0]["lat"])
	lon = float(data[0]["lon"])

	return json.dumps({"latitude": lat, "longitude": lon})

