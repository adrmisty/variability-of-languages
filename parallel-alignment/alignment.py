def read(file1_path, file2_path, num_lines):
    lines = []

    try:
        with open(file1_path, 'r', encoding='utf-8') as file1, open(file2_path, 'r', encoding='utf-8') as file2:
            
            for _ in range(num_lines):
                line1 = file1.readline().strip()
                line2 = file2.readline().strip()
                if not line1 or not line2: 
                    break
                lines.append((line1, line2))

    except FileNotFoundError as e:
        print(f"File not found error: {e}")
    except Exception as e:
        print(f"Error: {e}")

    return lines

def differ(parallel, th):
    counts = [(len(g.split()), len(s.split()), g, s) for g, s in parallel]
    diff = [(c1, c2, a, b) for c1, c2, a, b in counts if abs(c1 - c2) > th]
    
    for (c1, c2, a, b) in diff:
        d = abs(c1 - c2)
        print(f"> Diff: {d} words\n" +
              f"[{len(a.split(" "))}] - {a}\n" +
              f"[{len(b.split(" "))}] - {b}\n")
        
    return diff

data = './data/ufal-nla-v1'
a = '.ell'  # greek
b = '.spa'  # spanish

# parameters
lines = 500
thr = 5

parallel = read(data + a, data + b, lines)
differ(parallel, thr)