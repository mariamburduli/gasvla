import json, re, glob, sys

fp = glob.glob('/Users/mariami/.claude/projects/-Users-mariami-Documents-my-project/a4305a6b-94b1-4ee5-819a-d053594f4675/tool-results/mcp-dbedb88e*get_metadata*.txt')[0]
data = json.load(open(fp))
text = ''.join(p['text'] for p in data)
lines = text.split('\n')

# Each line: indent, tag (frame/instance/text/group/vector...), id, name, w, h
row_re = re.compile(r'^(\s*)<(\w+) id="([^"]+)" name="([^"]+)"(?:[^>]*?width="([^"]+)" height="([^"]+)")?')

nodes = []  # (depth, tag, id, name, w, h)
for ln in lines:
    m = row_re.match(ln)
    if not m:
        continue
    indent, tag, nid, name, w, h = m.groups()
    depth = len(indent) // 2
    nodes.append((depth, tag, nid, name, w or '', h or ''))

# Top-level frames are depth==1 (canvas is depth 0)
# Build a structure: for each top-level frame, collect descendant nodes that look like triggers.
TRIGGER_HINT = re.compile(r'(cta|btn|button|tabbar|tab\b|eventcard|search|chip|row|card|link|close|back|pill|toggle|star|rating|member|avatar|fab|nav|input|field|otp|segment|radio|checkbox|altchip|loadmore|map|pin|primary|secondary|ghost|send|submit|join|apply|filter|reason|contact|alt|x\b|✕|sos|share)', re.I)

frames = []
cur = None
for i,(depth, tag, nid, name, w, h) in enumerate(nodes):
    if depth == 1 and tag == 'frame':
        cur = {'id': nid, 'name': name, 'children': []}
        frames.append(cur)
    elif cur is not None and depth >= 2:
        cur['children'].append((depth, tag, nid, name, w, h))

out = []
for fr in frames:
    out.append(f"\n=== {fr['id']}  {fr['name']} ===")
    for (depth, tag, nid, name, w, h) in fr['children']:
        is_trigger = bool(TRIGGER_HINT.search(name))
        mark = '  <<<' if is_trigger else ''
        indent = '  ' * (depth-1)
        out.append(f"{indent}{tag} {nid} '{name}' {w}x{h}{mark}")

open('/Users/mariami/Documents/my project/08_Final_Working_on_Wireframes_&_Ui/_proto_nodemap.txt','w').write('\n'.join(out))
print("frames:", len(frames))
print("total nodes:", len(nodes))
print("wrote _proto_nodemap.txt", len('\n'.join(out)), "chars")
