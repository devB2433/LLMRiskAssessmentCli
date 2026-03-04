"""Main entry point for CLI module.

This is a module entry point that redirects to the main start.py script.
For direct execution, use: python start.py
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# Import and run the main function from start.py
if __name__ == '__main__':
    # Import the main function from start module
    import start
    start.main()

