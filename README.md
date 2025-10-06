# E*TRADE MCP Server

Model Context Protocol (MCP) server for E*TRADE API, enabling LLMs like Claude to retrieve stock and options market data.

## Features

- **OAuth 1.0 Authentication** - Secure, persistent token storage
- **Stock Quotes** - Real-time and delayed stock quotes
- **Options Data** - Options chains and quotes
- **Claude Integration** - Works seamlessly with Claude Desktop

## Prerequisites

- Python 3.10 or higher
- E*TRADE account
- E*TRADE API credentials ([Get them here](https://developer.etrade.com))
- `uv` package manager ([Install here](https://github.com/astral-sh/uv))

## Installation

### 1. Install uv (if not already installed)

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. Clone and Setup Project

```bash
cd etrade-mcp

# Create virtual environment
uv venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install dependencies
uv pip install -e .
```

### 3. Configure Environment

Create a `.env` file in the project root:

```bash
# Copy example file
cp .env.example .env

# Edit .env with your credentials
```

**.env file:**
```env
ETRADE_CONSUMER_KEY=your_consumer_key_here
ETRADE_CONSUMER_SECRET=your_consumer_secret_here
ETRADE_ENVIRONMENT=sandbox
```

**Important:** Start with `sandbox` environment for testing!

## OAuth Setup

Run the one-time OAuth setup:

```bash
python -m server.auth.setup
```

This will:
1. Open your browser for E*TRADE authorization
2. Prompt you to enter the verification code
3. Save encrypted OAuth tokens locally

## Running Tests

```bash
# Install dev dependencies
uv pip install -e ".[dev]"

# Run all tests
pytest

# Run with coverage
pytest --cov=server tests/

# Run specific test file
pytest tests/test_token_store.py -v
```

## Claude Desktop Configuration

Add to your Claude Desktop config file:

**macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "etrade": {
      "command": "uv",
      "args": [
        "--directory",
        "/absolute/path/to/etrade-mcp",
        "run",
        "python",
        "-m",
        "server.main"
      ]
    }
  }
}
```

Replace `/absolute/path/to/etrade-mcp` with your actual project path.

## Usage with Claude

After setup, you can ask Claude:

- "What's the current price of Apple stock?"
- "Get quotes for AAPL, MSFT, and GOOGL"
- "Show me the option chain for Tesla"
- "What are the Greeks for AAPL January calls at $180 strike?"

## Available Tools

### Stock Quotes

**`get_stock_quote`** - Get quote for a single stock
- Input: `symbol` (e.g., "AAPL")
- Returns: Price, volume, bid/ask, change, etc.

**`get_batch_quotes`** - Get quotes for multiple stocks
- Input: `symbols` (array, up to 25)
- Returns: Quotes for all requested symbols

### Options Data

**`get_option_chains`** - Get options chain data
- Input: `symbol`, optional `expiry_month`, `option_type`
- Returns: Available strikes, expirations, bid/ask, Greeks

**`get_option_quote`** - Get specific option quotes
- Input: `option_symbols` (array of OSI symbols)
- Returns: Detailed option quote data

## Project Structure

```
etrade-mcp/
├── server/
│   ├── auth/
│   │   ├── oauth_manager.py    # OAuth session management
│   │   ├── token_store.py      # Secure token storage
│   │   └── setup.py            # OAuth setup script
│   ├── tools/
│   │   ├── stock_quotes.py     # Stock quote tools
│   │   └── options_quotes.py   # Options tools
│   ├── config.py               # Configuration
│   └── main.py                 # MCP server entry point
├── tests/
│   ├── test_token_store.py
│   └── test_auth.py
├── .env.example
├── pyproject.toml
└── README.md
```

## Development Status

### ✅ Week 1 Complete (Foundation)
- [x] Project setup
- [x] Configuration management
- [x] OAuth manager with token storage
- [x] OAuth setup script
- [x] Unit tests for auth components

### 🔄 Week 2 In Progress (Stock Data)
- [ ] Stock quote tools implementation
- [ ] MCP server integration
- [ ] Testing with E*TRADE sandbox

### 📋 Week 3 Planned (Options Data)
- [ ] Options chain tools
- [ ] Options quote tools
- [ ] Full integration testing

## Security Notes

- **Never commit `.env` file** - Contains sensitive credentials
- **Tokens are encrypted** - Stored in `.etrade_tokens.enc`
- **Use sandbox first** - Test thoroughly before production
- **Environment variable for key** - Set `ETRADE_TOKEN_KEY` in production

## Troubleshooting

### OAuth Setup Fails
- Verify consumer key and secret are correct
- Check you're using the right environment (sandbox/production)
- Ensure your E*TRADE account has API access

### "No tokens found" Error
- Run `python -m server.auth.setup` to authenticate
- Check `.etrade_tokens.enc` file exists
- Verify `ETRADE_TOKEN_KEY` is consistent

### Import Errors
- Ensure virtual environment is activated
- Run `uv pip install -e .` to install dependencies

## Resources

- [E*TRADE API Documentation](https://developer.etrade.com)
- [Model Context Protocol](https://modelcontextprotocol.io)
- [Implementation Plan](docs/ai_dev/mcp-server-focused-plan.md)

## License

MIT

## Contributing

Contributions welcome! Please:
1. Follow test-driven development
2. Add tests for new features
3. Update documentation
4. Test with sandbox environment first
