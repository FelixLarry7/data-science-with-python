import csv
import hashlib
import io

def describe(data):
    rows = list(csv.DictReader(io.StringIO(data.decode())))
    values = [int(row["value"]) for row in rows]
    digest = hashlib.sha256(data).hexdigest()[:12]
    return digest, len(rows), sum(values) / len(values)

original = b"id,value\nA,4\nB,6\n"
changed = b"id,value\nA,4\nB,8\n"
reordered = b"id,value\nB,6\nA,4\n"
for source in (original, changed, reordered):
    print(*describe(source))
