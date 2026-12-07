import os

JOKE = "In 200 feet, turn left. You went right. Love that for us. Recalculating with unwavering confidence to a place I have never seen."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(path)

if __name__ == "__main__":
    main()
