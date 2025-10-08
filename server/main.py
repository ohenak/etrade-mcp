"""E*TRADE MCP Server - Main entry point."""
import asyncio
import logging
import sys
from mcp.server import Server
from mcp.server.stdio import stdio_server

from server.config import Config
from server.auth.oauth_manager import OAuthSessionManager
from server.tools.stock_quotes import StockQuoteTools
from server.tools.options_quotes import OptionsQuoteTools
from server.tools.oauth_tools import OAuthTools


# Configure logging for MCP (use stderr, not stdout!)
def setup_logging(config: Config):
    """Setup logging to file and stderr."""
    logging.basicConfig(
        level=getattr(logging, config.log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(config.log_file),
            logging.StreamHandler(sys.stderr)  # Important: use stderr, not stdout!
        ]
    )


async def main():
    """Main server entry point."""
    # Load configuration
    try:
        config = Config.from_env()
    except Exception as e:
        print(f"[ERROR] Failed to load configuration: {e}", file=sys.stderr)
        print("\nMake sure you have created a .env file with:", file=sys.stderr)
        print("  ETRADE_CONSUMER_KEY=your_key", file=sys.stderr)
        print("  ETRADE_CONSUMER_SECRET=your_secret", file=sys.stderr)
        print("  ETRADE_ENVIRONMENT=sandbox", file=sys.stderr)
        sys.exit(1)

    setup_logging(config)

    logger = logging.getLogger(__name__)
    logger.info("Starting E*TRADE MCP Server")
    logger.info(f"Environment: {config.environment}")

    # Initialize OAuth session manager
    try:
        session_manager = OAuthSessionManager(config)
        # Try to get session to verify tokens exist
        try:
            session_manager.get_session()
            logger.info("OAuth tokens loaded successfully")
        except RuntimeError as e:
            logger.error(str(e))
            print(f"\n[ERROR] {e}", file=sys.stderr)
            print("\nPlease run OAuth setup first:", file=sys.stderr)
            print("  python -m server.auth.setup", file=sys.stderr)
            sys.exit(1)
    except Exception as e:
        logger.error(f"Failed to initialize OAuth manager: {e}")
        sys.exit(1)

    # Initialize tool handlers
    stock_tools = StockQuoteTools(session_manager)
    options_tools = OptionsQuoteTools(session_manager)
    oauth_tools = OAuthTools(session_manager)

    # Create MCP server
    server = Server("etrade-mcp")

    # Register list_tools handler
    @server.list_tools()
    async def list_tools():
        """List available tools."""
        logger.info("list_tools called")
        return [
            oauth_tools.get_setup_oauth_tool_def(),
            stock_tools.get_quote_tool_def(),
            stock_tools.get_batch_quotes_tool_def(),
            options_tools.get_option_chains_tool_def(),
            options_tools.get_option_quote_tool_def(),
        ]

    # Register call_tool handler
    @server.call_tool()
    async def call_tool(name: str, arguments: dict):
        """Handle tool calls."""
        logger.info(f"Tool called: {name} with args: {arguments}")

        try:
            # Handle OAuth setup tool
            if name == "setup_oauth":
                verification_code = arguments.get("verification_code")
                return await oauth_tools.setup_oauth(verification_code)

            # Check if OAuth is needed for other tools
            try:
                session_manager.get_session()
            except RuntimeError as e:
                # OAuth not set up yet - return helpful message to LLM user
                error_msg = (
                    "E*TRADE OAuth authentication required. "
                    "Please call the 'setup_oauth' tool first. "
                    "This will open a browser for authorization."
                )
                logger.warning(f"OAuth required for tool {name}")
                raise RuntimeError(error_msg)

            if name == "get_stock_quote":
                return await stock_tools.get_quote(arguments["symbol"])

            elif name == "get_batch_quotes":
                return await stock_tools.get_batch_quotes(arguments["symbols"])

            elif name == "get_option_chains":
                return await options_tools.get_option_chains(
                    symbol=arguments["symbol"],
                    expiry_month=arguments.get("expiry_month"),
                    option_type=arguments.get("option_type", "ALL")
                )

            elif name == "get_option_quote":
                return await options_tools.get_option_quote(arguments["option_symbols"])

            else:
                raise ValueError(f"Unknown tool: {name}")

        except Exception as e:
            logger.error(f"Error executing tool {name}: {e}")
            raise

    # Run server with stdio transport
    logger.info("Server ready, starting stdio transport")
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
