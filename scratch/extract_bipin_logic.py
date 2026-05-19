import os
import re

def get_bipin_logic():
    bypasser_dir = 'temp_repos/bipin_repo/src/sites/bypasser'
    logic = {}
    for filename in os.listdir(bypasser_dir):
        if filename.endswith('.py'):
            with open(os.path.join(bypasser_dir, filename), 'r') as f:
                content = f.read()
                # Extract URL patterns if any
                patterns = re.findall(r"r'([^']+)'", content)
                logic[filename[:-3]] = {
                    'content': content,
                    'patterns': patterns
                }
    return logic

bipin_logic = get_bipin_logic()
print(f"Bipin Logic Files: {len(bipin_logic)}")
