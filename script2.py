import sys
import os

def get_unique_kmers(filename, k=3):
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    sequence = ""
    
    # Read the file and extract the sequence
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(">"):
                continue
            sequence += line

    # Sliding window to find unique k-mers
    unique_kmers = set()
    
    # We iterate until (length - k + 1) to ensure the last window is exactly k long
    for i in range(len(sequence) - k + 1):
        kmer = sequence[i:i+k]
        unique_kmers.add(kmer)

    print(f"Sequence Length: {len(sequence)} bp")
    print(f"Unique {k}-mers found: {len(unique_kmers)}")
    
    # Optional: print the actual k-mers if the set is small
    if len(unique_kmers) < 20:
        print(f"K-mers: {sorted(list(unique_kmers))}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python kmer_count.py <filename.fa>")
        sys.exit(1)

    get_unique_kmers(sys.argv[1], k=3)
