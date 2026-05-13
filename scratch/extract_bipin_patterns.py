import os
import re

bypasser_dir = 'temp_repos/bipin_repo/src/sites/bypasser'
bipin_mappings = {}

for filename in os.listdir(bypasser_dir):
    if filename.endswith('.py'):
        with open(os.path.join(bypasser_dir, filename), 'r') as f:
            content = f.read()
            # Look for URL_PATTERNS
            patterns = re.findall(r"r'([^']+)'", content)
            if not patterns:
                # Try double quotes
                patterns = re.findall(r'r"([^"]+)"', content)
            
            bipin_mappings[filename[:-3]] = patterns

for k, v in bipin_mappings.items():
    print(f"{k}: {v}")
