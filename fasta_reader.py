def read_fasta_file(file_path):
    records = []
    warnings = []

    fasta_file = open(file_path, "r")

    current_identifier = None
    line_number = 0

    for raw_line in fasta_file:
        line_number = line_number + 1
        line = raw_line.strip()

        if line == "":
            continue

        if line[0] == ">":
            current_identifier = line[1:]

            if current_identifier == "":
                current_identifier = "unnamed_sequence"
                warnings.append("Empty FASTA header at line " + str(line_number))

            record = {
                "identifier": current_identifier,
                "sequence": ""
            }

            records.append(record)

        elif current_identifier == None:
            warnings.append("Sequence before first header was ignored")

        else:
            records[-1]["sequence"] = records[-1]["sequence"] + line.upper()

    fasta_file.close()

    if len(records) == 0 and len(warnings) == 0:
        warnings.append("The file is empty or contains no FASTA records.")

    for record in records:
        if record["sequence"] == "":
            warnings.append("Sequence " + record["identifier"] + " is empty.")

    return records, warnings