# 👤 Author & Rights
# Tool Name: Scayid
# Author: Scayar
# All rights reserved © Scayar
# Website: scayar.com | Telegram: @im_scayar | Email: Scayar.exe@gmail.com | BuyMeACoffee: buymeacoffee.com/scayar
#!/usr/bin/env python3
"""
Entrypoint for Scayid - Modern Identity Generator
"""
import sys
import os

# Add the current directory to the path so we can import scayid
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from scayid import main

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        from rich.console import Console
        console = Console()
        console.print('\n[bold magenta]Exiting... Stay stealthy, operator.[/bold magenta]')
        sys.exit(0)
