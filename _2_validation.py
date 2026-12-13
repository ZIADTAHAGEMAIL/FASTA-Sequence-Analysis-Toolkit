VALID_DNA_CHARACTERS = "ACGTN"


def validate_dna_sequence(dna_sequence):
    invalid_characters = []

    is_empty = False

    if dna_sequence == "":
        is_empty = True

    for character in dna_sequence.upper():

        if character not in VALID_DNA_CHARACTERS:

            if character not in invalid_characters:
                invalid_characters.append(character)

    is_valid = True

    if is_empty == True:
        is_valid = False

    if len(invalid_characters) > 0:
        is_valid = False

    return {
        "is_valid": is_valid,
        "invalid_characters": invalid_characters,
        "is_empty": is_empty
    }