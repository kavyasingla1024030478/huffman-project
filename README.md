 Huffman Encoding Based File Compressor (Python)

Overview

This project implements lossless text compression and decompression using the Huffman Encoding algorithm.
It reduces file size by assigning shorter binary codes to frequently occurring characters, ensuring efficient storage while preserving data integrity.



Concepts Used
	•	Greedy Algorithms
	•	Priority Queue (Min-Heap)
	•	Binary Trees
	•	Recursion
	•	File Handling
    
 How It Works
	1.	Reads text from an input file
	2.	Builds a frequency table of characters
	3.	Constructs a Huffman Tree using a priority queue
	4.	Generates prefix-free binary codes
	5.	Compresses the text into a binary string
	6.	Decompresses it back to original text