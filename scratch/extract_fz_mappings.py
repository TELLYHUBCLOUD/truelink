import re

with open('temp_repos/fz_repo/FZBypass/core/bypass_checker.py', 'r') as f:
    content = f.read()

# Extract transcript calls
transcript_matches = re.findall(r'elif bool\(match\(r"https\?:\\\/\\\/([^.]+)\\.\S+", link\)\):\s+blink = await transcript\(\s+link, "([^"]+)", "([^"]+)", ([0-9.]+)\s+\)', content, re.MULTILINE)

fz_transcript_map = {}
for domain_pattern, base_url, ref_url, sltime in transcript_matches:
    fz_transcript_map[domain_pattern] = {
        'base_url': base_url,
        'ref_url': ref_url,
        'sltime': sltime
    }

print(f"FZ Transcript Mappings: {len(fz_transcript_map)}")
for k, v in fz_transcript_map.items():
    print(f"{k}: {v}")
