# DNA_COMPLEMENT_TABLE = str.maketrans({"A":"T", "T":"A", "C":"G", "G":"C", "N":"N"})

# def get_complement_sequence(dna_sequence):
#     return dna_sequence.upper().translate(DNA_COMPLEMENT_TABLE)

# def get_reverse_complement_sequence(dna_sequence):
#     return get_complement_sequence(dna_sequence)[::-1]


def get_complement_sequence(dna_sequence):
    dna_sequence = dna_sequence.upper()

    complement = ""

    for character in dna_sequence:

        if character == "A":
            complement = complement + "T"

        elif character == "T":
            complement = complement + "A"

        elif character == "C":
            complement = complement + "G"

        elif character == "G":
            complement = complement + "C"

        elif character == "N":
            complement = complement + "N"

        else:
            complement = complement + character    

    return complement


def get_reverse_complement_sequence(dna_sequence):
    complement = get_complement_sequence(dna_sequence)

    reverse_complement = ""

    for character in complement:
        reverse_complement = character + reverse_complement

    return reverse_complement