from frequency import build_frequency_table
from tree import build_huffman_tree, generate_codes
from compress import compress
from decompress import decompress

# Read input file
with open("sample.txt", "r") as file:
    text = file.read()

# Step 1: Frequency table
freq_table = build_frequency_table(text)

# Step 2: Build Huffman Tree
root = build_huffman_tree(freq_table)

# Step 3: Generate Huffman codes
codes = {}
generate_codes(root, "", codes)

# Step 4: Compress and Decompress
compressed_text = compress(text, codes)
decompressed_text = decompress(compressed_text, root)

# Output
print("Huffman Codes:")
for char, code in codes.items():
    print(f"{repr(char)} : {code}")

print("\nOriginal size:", len(text) * 8, "bits")
print("Compressed size:", len(compressed_text), "bits")
print("Compression successful:", text == decompressed_text)