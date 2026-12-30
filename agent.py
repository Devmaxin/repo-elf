# Repo Elf - runs on a Fly.io Sprite with the GitHub connector attached.
# The connector injects GitHub credentials at the network layer; no token in code.
# Usage on the Sprite:  python3 agent.py owner/repo
import json, sys, urllib.request, datetime
repo = sys.argv[1] if len(sys.argv) > 1 else 'Devmaxin/repo-elf'
req = urllib.request.Request(f'https://api.github.com/repos/{repo}/issues?state=open&per_page=50', headers={'Accept':'application/vnd.github+json','User-Agent':'repo-elf'})
items = json.load(urllib.request.urlopen(req))
def score(x):
    age = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(x['created_at'].replace('Z','+00:00'))).days
    return len(x['labels'])*2 + x['comments'] + (3 if age > 7 else 0)
for kind, group in [('Pull requests',[x for x in items if 'pull_request' in x]), ('Issues',[x for x in items if 'pull_request' not in x])]:
    print(f"\n{kind} ({len(group)})")
    for x in sorted(group, key=score, reverse=True):
        print(f"  #{x['number']} {x['title']}  score={score(x)} {x['html_url']}")
print('\nElf verdict: start at the top.')
