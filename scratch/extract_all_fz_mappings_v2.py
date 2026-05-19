import re

with open('temp_repos/fz_repo/FZBypass/core/bypass_checker.py', 'r') as f:
    content = f.read()

# Extract all mappings
mappings = []

# Variation 1: elif bool(match(r"...", link)): blink = await func(...)
matches1 = re.finditer(r'elif bool\(match\(r"([^"]+)", link\)\):\s+blink = await ([a-zA-Z0-9_]+)\((.*?)\)', content, re.MULTILINE)
for m in matches1:
    mappings.append({'regex': m.group(1), 'func': m.group(2), 'args': m.group(3)})

# Variation 2: elif bool(match(r"...", link)): return await func(...)
matches2 = re.finditer(r'elif bool\(match\(r"([^"]+)", link\)\):\s+return await ([a-zA-Z0-9_]+)\((.*?)\)', content, re.MULTILINE)
for m in matches2:
    mappings.append({'regex': m.group(1), 'func': m.group(2), 'args': m.group(3)})

# Variation 3: if bool(match(r"...", link)): return await func(...)
matches3 = re.finditer(r'if bool\(match\(r"([^"]+)", link\)\):\s+return await ([a-zA-Z0-9_]+)\((.*?)\)', content, re.MULTILINE)
for m in matches3:
    mappings.append({'regex': m.group(1), 'func': m.group(2), 'args': m.group(3)})

print(f"Total mappings found: {len(mappings)}")
for m in mappings:
    print(m)
