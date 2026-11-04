"""Configuration for SchoolGo; loads secrets from the environment."""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

OPENAI_API_KEY=<redacted>
if not OPENAI_API_KEY: <redacted>
    raise ValueError(
        "OPENAI_API_KEY environment variable is not set. "
        "Please set it in your .env file or environment."
    )

