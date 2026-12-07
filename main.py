import os

LINE = "★★☆☆☆ — warms my laundry before I sit on it and opens doors on the first meow. Docking three stars because he closes the bathroom door like I don't live here."
print(LINE)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if out_dir:
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)
