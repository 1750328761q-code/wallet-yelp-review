"""
A worn-out wallet's Yelp-style review of its owner's spending.
"""

from pathlib import Path

def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    entry_line = "\u2605\u2605\u2606\u2606\u2606 \"Came in for one essential, left financing a subscription, two snacks, and a whole new personality \u2014 would not recommend, will be back tomorrow.\""
    
    output_file = output_dir / "entry.txt"
    output_file.write_text(entry_line, encoding="utf-8")

if __name__ == "__main__":
    main()
