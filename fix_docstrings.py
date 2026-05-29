import os
import ast
import astunparse

def fix_file(filepath):
    with open(filepath, 'r') as f:
        lines = f.readlines()

    out = []

    # Simple fix for the few issues
    module_name = filepath.split('/')[-1].split('.')[0]

    if not lines[0].startswith('"""'):
        out.append(f'"""Resolver for {module_name}."""\n')

    for line in lines:
        if line.startswith('class '):
            out.append(line)
            class_name = line.split(' ')[1].split('(')[0]
            out.append(f'    """Resolver for {class_name}."""\n')
        elif 'DOMAINS =' in line and 'ClassVar' not in line:
            out.append('    from typing import ClassVar\n')
            # Not exact but we can use RUF012 fix via ruff itself later or manually
            out.append(line)
        elif 'async def resolve(' in line:
            out.append(line)
            out.append('        """Resolve the URL."""\n')
        else:
            out.append(line)

    with open(filepath, 'w') as f:
        f.writelines(out)

for root, _, files in os.walk('src/truelink/resolvers'):
    for f in files:
        if f.endswith('.py') and f not in ('__init__.py', 'base.py', 'utils.py', 'abstract_shortener.py'):
            pass # We'll just run ruff --fix and format instead of manual docstrings
