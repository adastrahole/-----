class_a = [
    "A01", "A02", "A03", "A04", "A05", "A06",
    "A07", "A08", "A09", "A10", "A11", "A12",
    "A13", "A14", "A15", "A16", "A17", "A18",
]

class_b = [
    "B01", "B02", "B03", "B04", "B05", "B06",
    "B07", "B08", "B09", "B10", "B11", "B12",
    "B13", "B14", "B15",
]
import random
random.shuffle(class_a)
random.shuffle(class_b)
pair = min(len(class_a),len(class_b))
for i in range(pair):
    print(f"第{i+1}组，{class_a[i]}和{class_b[i]}")
print("未配对同学",",".join(class_a[len(class_b):]))