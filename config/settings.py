"""
Configuration settings for TopstepX Analytics
"""
import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # python-dotenv is optional when credentials are entered via UI

# Base paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# TopstepX API Configuration
TOPSTEPX_BASE_URL = "https://api.topstepx.com/api"
TOPSTEPX_USERNAME = os.getenv("TOPSTEPX_USERNAME", "")
TOPSTEPX_API_KEY = os.getenv("TOPSTEPX_API_KEY", "")

# Database Configuration
DATABASE_PATH = os.getenv("DATABASE_PATH", str(DATA_DIR / "trades.db"))

# Data Collection Settings
DEFAULT_LOOKBACK_DAYS = 30
MAX_LOOKBACK_DAYS = 90


def is_live_account(account: dict) -> bool:
    """Check if an account is a LIVE account (TopstepX funded)."""
    return 'TOPX' in account.get('name', '').upper()


def filter_live_accounts(accounts: list) -> list:
    """Filter a list of accounts to only LIVE (TOPX) accounts."""
    return [a for a in accounts if is_live_account(a)]