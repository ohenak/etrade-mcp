"""Stock quote tools for MCP server."""
from typing import Any
from mcp.types import Tool, TextContent
import json
import logging

logger = logging.getLogger(__name__)


class StockQuoteTools:
    """Tools for retrieving stock quotes."""

    def __init__(self, session_manager):
        self.session_manager = session_manager

    # Tool definition
    def get_quote_tool_def(self) -> Tool:
        """Define get_stock_quote tool."""
        return Tool(
            name="get_stock_quote",
            description="Get real-time or delayed quote for a stock symbol including price, volume, bid/ask, and daily change.",
            inputSchema={
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "Stock ticker symbol (e.g., AAPL, MSFT, TSLA)",
                        "pattern": "^[A-Z]{1,5}$"
                    }
                },
                "required": ["symbol"]
            }
        )

    def get_batch_quotes_tool_def(self) -> Tool:
        """Define get_batch_quotes tool."""
        return Tool(
            name="get_batch_quotes",
            description="Get quotes for multiple stock symbols in a single request (up to 25 symbols).",
            inputSchema={
                "type": "object",
                "properties": {
                    "symbols": {
                        "type": "array",
                        "items": {"type": "string", "pattern": "^[A-Z]{1,5}$"},
                        "description": "Array of stock symbols",
                        "minItems": 1,
                        "maxItems": 25
                    }
                },
                "required": ["symbols"]
            }
        )

    # Tool implementations
    async def get_quote(self, symbol: str) -> list[TextContent]:
        """Get quote for a single stock symbol."""
        try:
            session = self.session_manager.get_session()
            base_url = self.session_manager.config.base_url

            # Call E*TRADE API
            url = f"{base_url}/v1/market/quote/{symbol}.json"
            response = session.get(url)

            logger.debug(f"GET {url} - Status: {response.status_code}")

            if response.status_code != 200:
                return [TextContent(
                    type="text",
                    text=f"Error fetching quote for {symbol}: HTTP {response.status_code}"
                )]

            data = response.json()
            quote_info = self._format_quote(data, symbol)

            return [TextContent(
                type="text",
                text=json.dumps(quote_info, indent=2)
            )]

        except Exception as e:
            logger.error(f"Error getting quote for {symbol}: {e}")
            return [TextContent(
                type="text",
                text=f"Error: {str(e)}"
            )]

    async def get_batch_quotes(self, symbols: list[str]) -> list[TextContent]:
        """Get quotes for multiple symbols."""
        try:
            session = self.session_manager.get_session()
            base_url = self.session_manager.config.base_url

            # Join symbols with comma
            symbols_str = ",".join(symbols)

            # Call E*TRADE API
            url = f"{base_url}/v1/market/quote/{symbols_str}.json"
            response = session.get(url)

            logger.debug(f"GET {url} - Status: {response.status_code}")

            if response.status_code != 200:
                return [TextContent(
                    type="text",
                    text=f"Error fetching quotes: HTTP {response.status_code}"
                )]

            data = response.json()
            quotes = self._format_batch_quotes(data)

            return [TextContent(
                type="text",
                text=json.dumps(quotes, indent=2)
            )]

        except Exception as e:
            logger.error(f"Error getting batch quotes: {e}")
            return [TextContent(
                type="text",
                text=f"Error: {str(e)}"
            )]

    # Helper methods
    def _format_quote(self, data: dict, symbol: str) -> dict:
        """Format single quote response."""
        if "QuoteResponse" not in data or "QuoteData" not in data["QuoteResponse"]:
            return {"error": "Invalid quote response", "symbol": symbol}

        quotes = data["QuoteResponse"]["QuoteData"]
        if not quotes:
            return {"error": "No quote data found", "symbol": symbol}

        quote = quotes[0]
        all_data = quote.get("All", {})
        product = quote.get("Product", {})

        return {
            "symbol": product.get("symbol", symbol),
            "company_name": product.get("companyName", ""),
            "security_type": product.get("securityType", ""),
            "last_price": all_data.get("lastTrade"),
            "change": all_data.get("changeClose"),
            "change_percent": all_data.get("changeClosePercentage"),
            "bid": all_data.get("bid"),
            "bid_size": all_data.get("bidSize"),
            "ask": all_data.get("ask"),
            "ask_size": all_data.get("askSize"),
            "volume": all_data.get("totalVolume"),
            "day_high": all_data.get("high"),
            "day_low": all_data.get("low"),
            "open": all_data.get("open"),
            "previous_close": all_data.get("previousClose"),
            "timestamp": quote.get("dateTime")
        }

    def _format_batch_quotes(self, data: dict) -> dict:
        """Format batch quotes response."""
        if "QuoteResponse" not in data or "QuoteData" not in data["QuoteResponse"]:
            return {"error": "Invalid quote response", "quotes": []}

        quotes = data["QuoteResponse"]["QuoteData"]
        formatted_quotes = []

        for quote in quotes:
            symbol = quote.get("Product", {}).get("symbol", "UNKNOWN")
            formatted_quotes.append(self._format_quote({"QuoteResponse": {"QuoteData": [quote]}}, symbol))

        return {
            "count": len(formatted_quotes),
            "quotes": formatted_quotes
        }
