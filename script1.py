import sys
import os

def get_fasta_length(filename):
    # Check if the file exists
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    sequence_length = 0
    header = ""

    with open(filename, 'r') as fasta_file:
        for line in fasta_file:
            line = line.strip()
            
            # Skip empty lines
            if not line:
                continue
                
            # Store the header line
            if line.startswith(">"):
                header = line[1:]  # Remove the '>' character
            else:
                # Add the length of the current sequence line
                sequence_length += len(line)

    if header:
        print(f"Record: {header}")
        print(f"Length: {sequence_length} bp")
    else:
        print("Error: No valid FASTA record found.")

if __name__ == "__main__":
    # Ensure a filename was provided as an argument
    if len(sys.argv) < 2:
        print("Usage: python parse_fasta.py <filename.fa>")
        sys.exit(1)

    get_fasta_length(sys.argv[1])


