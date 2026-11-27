
# Basic Bioinformatics Sequence Analysis
# Project: Human TP53 Reference Transcript

from collections import Counter

# Paste the DNA/RNA sequence from NCBI FASTA below.
# Remove the FASTA header before pasting.

sequence = """
PASTE_YOUR_SEQUENCE_HERE
"""

# Clean the sequence
sequence = "".join(sequence.split()).upper()

# Remove placeholder if sequence has not been added
if not sequence or "PASTE_YOUR_SEQUENCE_HERE" in sequence:
    print("Please paste the FASTA sequence into the code.")
else:
    # Count nucleotides
    counts = Counter(sequence)

    length = len(sequence)

    A = counts.get("A", 0)
    T = counts.get("T", 0)
    U = counts.get("U", 0)
    G = counts.get("G", 0)
    C = counts.get("C", 0)

    # Use T for DNA or U for RNA
    gc_content = ((G + C) / length) * 100

    print("TP53 Sequence Analysis")
    print("--------------------")
    print("Sequence length:", length)
    print("A count:", A)
    print("T count:", T)
    print("U count:", U)
    print("G count:", G)
    print("C count:", C)
    print("GC content:", round(gc_content, 2), "%")
