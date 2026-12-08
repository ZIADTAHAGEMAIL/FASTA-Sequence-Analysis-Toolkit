
def calculate_sequence_statistics(dna_sequence):
    dna_sequence = dna_sequence.upper()

    adenine_count = dna_sequence.count("A")
    cytosine_count = dna_sequence.count("C")
    guanine_count = dna_sequence.count("G")
    thymine_count = dna_sequence.count("T")
    unknown_base_count = dna_sequence.count("N")

    sequence_length = len(dna_sequence)

    known_base_count = (
        adenine_count + cytosine_count +
        guanine_count + thymine_count
    )

    gc_percentage = 0

    if known_base_count > 0:
        gc_percentage = (guanine_count + cytosine_count) / known_base_count * 100

    unknown_base_percentage = 0

    if sequence_length > 0:
        unknown_base_percentage = unknown_base_count / sequence_length * 100

    return {
        "sequence_length": sequence_length,
        "adenine_count": adenine_count,
        "cytosine_count": cytosine_count,
        "guanine_count": guanine_count,
        "thymine_count": thymine_count,
        "unknown_base_count": unknown_base_count,
        "gc_percentage": gc_percentage,
        "unknown_base_percentage": unknown_base_percentage
    }


def find_longest_and_shortest_sequences(valid_sequence_records):
    if len(valid_sequence_records) == 0:
        return None, None

    longest = valid_sequence_records[0]
    shortest = valid_sequence_records[0]

    for record in valid_sequence_records:

        if len(record["sequence"]) > len(longest["sequence"]):
            longest = record

        if len(record["sequence"]) < len(shortest["sequence"]):
            shortest = record

    return longest, shortest
