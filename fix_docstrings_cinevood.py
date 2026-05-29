import os
filepath = 'src/truelink/resolvers/scrapers/cinevood.py'
with open(filepath, 'r') as f:
    lines = f.readlines()

out = []
if not lines[0].startswith('"""'):
    out.append('"""Resolver for cinevood."""\n')

for i, line in enumerate(lines):
    out.append(line)
    if line.startswith('class CinevoodResolver(BaseResolver):'):
        out.append('    """Resolver for CinevoodResolver."""\n')
    elif 'async def resolve(' in line:
        out.append('        """Resolve the URL."""\n')

with open(filepath, 'w') as f:
    f.writelines(out)
