"""
MCP Server Proxy for v0.dev with OAuth Authentication
Exposes a tool to generate UI code via v0.dev API
"""

import os
import httpx
from dotenv import load_dotenv
from fastmcp import FastMCP
from fastmcp.server.auth import RemoteOAuthConfig

# Load environment variables
load_dotenv()

# Configuration
V0_API_KEY = os.getenv("V0_API_KEY")
V0_ENDPOINT = os.getenv("V0_ENDPOINT", "https://api.v0.dev/generate")  # PLACEHOLDER: Update with real v0 endpoint
OAUTH_ISSUER = os.getenv("OAUTH_ISSUER")
OAUTH_AUDIENCE = os.getenv("OAUTH_AUDIENCE")

# Validate required environment variables
if not V0_API_KEY:
    raise ValueError("V0_API_KEY environment variable is required")
if not OAUTH_ISSUER:
    raise ValueError("OAUTH_ISSUER environment variable is required")
if not OAUTH_AUDIENCE:
    raise ValueError("OAUTH_AUDIENCE environment variable is required")

# Initialize FastMCP server with OAuth
oauth_config = RemoteOAuthConfig(
    issuer=OAUTH_ISSUER,
    audience=OAUTH_AUDIENCE
)

mcp = FastMCP(
    name="v0-proxy",
    dependencies=["httpx", "python-dotenv"],
    auth=oauth_config
)

# HTTP client for making requests to v0.dev
http_client = httpx.AsyncClient(timeout=60.0)


@mcp.tool()
async def generate_ui(prompt: str) -> dict:
    """
    Generate UI code using v0.dev API

    Args:
        prompt: Description of the UI component to generate

    Returns:
        dict: Response from v0.dev containing generated code
    """
    try:
        # Prepare headers with v0 API key
        headers = {
            "Authorization": f"Bearer {V0_API_KEY}",
            "Content-Type": "application/json"
        }

        # Prepare request payload
        payload = {
            "prompt": prompt
        }

        # Call v0.dev API
        response = await http_client.post(
            V0_ENDPOINT,
            headers=headers,
            json=payload
        )

        # Check if request was successful
        if response.status_code != 200:
            error_message = f"v0.dev API error: {response.status_code}"
            try:
                error_detail = response.json()
                error_message += f" - {error_detail}"
            except:
                error_message += f" - {response.text}"

            return {
                "success": False,
                "error": error_message
            }

        # Return v0.dev response
        result = response.json()
        return {
            "success": True,
            "data": result
        }

    except httpx.TimeoutException:
        return {
            "success": False,
            "error": "Request to v0.dev timed out. Please try again."
        }
    except httpx.RequestError as e:
        return {
            "success": False,
            "error": f"Network error connecting to v0.dev: {str(e)}"
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Unexpected error: {str(e)}"
        }


@mcp.on_shutdown()
async def cleanup():
    """Clean up resources on shutdown"""
    await http_client.aclose()


if __name__ == "__main__":
    # Start server on all interfaces, port 8000
    mcp.run(host="0.0.0.0", port=8000)
