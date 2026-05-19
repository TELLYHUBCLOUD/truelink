import re

with open('temp_repos/fz_repo/FZBypass/core/bypass_checker.py', 'r') as f:
    content = f.read()

# Extract all mappings
mappings = []

# Pattern: elif bool(match(r"...", link)): return await func(link, ...)
matches = re.finditer(r'elif bool\(match\(r"([^"]+)", link\)\):\s+(?:return )?await ([a-zA-Z0-9_]+)\((.*?)\)', content, re.MULTILINE)

for m in matches:
    regex = m.group(1)
    func = m.group(2)
    args = m.group(3)
    mappings.append({
        'regex': regex,
        'func': func,
        'args': args
    })

print(f"Total mappings found: {len(mappings)}")
for m in mappings[:10]:
    print(m)
