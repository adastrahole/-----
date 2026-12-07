requests = [
    ["Y01", "A101", 10, 12],
    ["Y02", "A101", 9, 10],
    ["Y03", "A101", 11, 13],
    ["Y04", "B202", 11, 13],
    ["Y05", "A101", 12, 14],
    ["Y06", "A101", 8, 15],
    ["Y07", "B202", 9, 11],
    ["Y08", "C305", 18, 20],
    ["Y09", "A101", 14, 16],
    ["Y10", "C305", 10, 12],
    ["Y11", "B202", 12, 14],
    ["Y12", "D406", 16, 18],
    ["Y13", "C305", 11, 19],
    ["Y14", "B202", 13, 15],
    ["Y15", "A101", 8, 9],
    ["Y16", "D406", 14, 16],
    ["Y17", "A101", 10, 12],
    ["Y18", "C305", 12, 16],
    ["Y19", "D406", 15, 17],
    ["Y20", "B202", 8, 9],
    ["Y21", "C305", 20, 22],
    ["Y22", "D406", 19, 21],
    ["Y23", "D406", 13, 15],
    ["Y24", "D406", 13, 14],
]
accept_room = {}
results = []
for name,room,start,end in requests:
    accept_room.setdefault(room,[])
    conflict = any(start < r["end"] and end >r["start"] for r in accept_room[room])
    if conflict:
        results.append((name,"冲突"))
    else:
        accept_room[room].append({"id":name,"start": start,"end": end})
        results.append((name,"通过"))

print("处理结果")
for i,j in results:
    print(i,j)
for room in sorted(accept_room):
    print(room)
    for r in sorted(accept_room[room],key = lambda m:m['start']):
        print(r)
