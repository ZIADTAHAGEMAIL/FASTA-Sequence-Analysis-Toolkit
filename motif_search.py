def get_reverse_complement_motif(motif):
    return motif.upper().translate(str.maketrans("ACGTN", "TGCAN"))[::-1]

def find_all_motif_positions(dna_sequence, motif):
    positions = []
    search_start_position = 0
    while True:
        found_position = dna_sequence.find(motif, search_start_position)
        if found_position == -1:
            break
        positions.append(found_position)
        search_start_position = found_position + 1
    return positions

def search_motif_on_both_strands(dna_sequence, motif):
    dna_sequence = dna_sequence.upper()
    motif = motif.upper()
    if not motif:
        raise ValueError("Motif cannot be empty.")
    matches = []
    for position in find_all_motif_positions(dna_sequence, motif):
        matches.append({"strand":"+","zero_based_position":position,
                        "one_based_position":position + 1})
    reverse_motif = get_reverse_complement_motif(motif)
    if reverse_motif != motif:
        for position in find_all_motif_positions(dna_sequence, reverse_motif):
            matches.append({"strand":"-","zero_based_position":position,
                            "one_based_position":position + 1})
    return sorted(matches, key=lambda match:(match["zero_based_position"], match["strand"]))
