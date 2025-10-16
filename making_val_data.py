import os, shutil

train_dir = "datasets/train"
val_dir   = "datasets/val"
os.makedirs(val_dir, exist_ok=True)

for cls in os.listdir(train_dir):
    src = os.path.join(train_dir, cls)
    if not os.path.isdir(src):
        continue
    dst = os.path.join(val_dir, cls)
    os.makedirs(dst, exist_ok=True)

    files = [f for f in sorted(os.listdir(src)) if f.lower().endswith((".png",".jpg",".jpeg"))]
    moved = 0
    i = 0
    while i < len(files) and moved < 50:   # take 50 per class
        shutil.move(os.path.join(src, files[i]), os.path.join(dst, files[i]))
        moved += 1
        i += 1
    print(cls, ": moved", moved, "to val")

print("done.")
