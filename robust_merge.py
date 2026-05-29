import os
import ast
from collections import defaultdict

def get_base_name(filename):
    name = filename[:-3]
    parts = name.split('_')
    if len(parts) > 1:
        # Check if the part before the last underscore makes sense as a base
        return "_".join(parts[:-1])
    return name

def parse_file(filepath):
    with open(filepath, 'r') as f:
        code = f.read()
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return None

    imports = []
    domains = []
    resolve_node = None

    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            imports.append(ast.unparse(node).strip())
        elif isinstance(node, ast.ClassDef):
            for item in node.body:
                if isinstance(item, ast.Assign):
                    for target in item.targets:
                        if isinstance(target, ast.Name) and target.id == 'DOMAINS':
                            if isinstance(item.value, ast.List):
                                domains = [elt.value for elt in item.value.elts if isinstance(elt, ast.Constant)]
                elif isinstance(item, ast.AsyncFunctionDef) and item.name == 'resolve':
                    resolve_node = item

    resolve_func = ast.unparse(resolve_node).strip() if resolve_node else None

    return {
        'filepath': filepath,
        'imports': set(imports),
        'domains': domains,
        'resolve_func': resolve_func,
    }

for root, _, files in os.walk('src/truelink/resolvers'):
    py_files = [f for f in files if f.endswith('.py') and f not in ('__init__.py', 'base.py', 'utils.py', 'abstract_shortener.py')]

    groups = defaultdict(list)
    for f in py_files:
        groups[get_base_name(f)].append(os.path.join(root, f))

    for base, group_files in groups.items():
        if len(group_files) > 1:
            parsed = [parse_file(f) for f in group_files]
            parsed = [p for p in parsed if p is not None and p['resolve_func'] is not None]

            logic_groups = defaultdict(list)
            for p in parsed:
                key = (frozenset(p['imports']), p['resolve_func'])
                logic_groups[key].append(p)

            for (imports, resolve_func), items in logic_groups.items():
                if len(items) > 1:
                    all_domains = []
                    for item in items:
                        all_domains.extend(item['domains'])

                    new_class_name = f"{base.replace('_', ' ').title().replace(' ', '')}Resolver"
                    if new_class_name[0].isdigit():
                        new_class_name = "Site" + new_class_name

                    out = []
                    future_import = [i for i in imports if '__future__' in i]
                    other_imports = [i for i in imports if '__future__' not in i]

                    if future_import:
                        out.append(future_import[0])
                        out.append("")

                    for imp in sorted(list(other_imports)):
                        out.append(imp)
                    out.append("")
                    out.append(f"class {new_class_name}(BaseResolver):")

                    domain_str = ", ".join(f'"{d}"' for d in sorted(set(all_domains)))
                    out.append(f"    DOMAINS = [{domain_str}]")
                    out.append("")

                    for line in resolve_func.split('\n'):
                        if line:
                            out.append("    " + line)
                        else:
                            out.append("")
                    out.append("")

                    for item in items:
                        os.remove(item['filepath'])
                        print(f"Removed {item['filepath']}")

                    new_filepath = os.path.join(root, base + '.py')
                    with open(new_filepath, 'w') as f:
                        f.write('\n'.join(out))
                    print(f"Created {new_filepath}")
