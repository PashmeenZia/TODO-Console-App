"""
Main entry point for the Todo CLI Application
"""

import sys
import os
# Add the project root directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.cli.menu import main as cli_main


def main():
    """
    Main entry point for the application
    """
    cli_main()


if __name__ == "__main__":
    main()