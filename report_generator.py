import csv

def export_text_report(path, input_path, results, warnings, longest, shortest, motif):
    lines = [
        "FASTA SEQUENCE QUALITY AND STATISTICS REPORT",
        "=" * 48, f"Input file: {input_path}",
        f"Total records: {len(results)}",
        f"Valid records: {sum(result['is_valid'] for result in results)}",
        f"Invalid records: {sum(not result['is_valid'] for result in results)}", ""
    ]
    if warnings:
        lines += ["FILE WARNINGS", *[f"- {warning}" for warning in warnings], ""]
    for result in results:
        lines += [f"Sequence: {result['identifier']}",
                  f"Original sequence: {result['sequence']}",
                  f"Validation: {'VALID' if result['is_valid'] else 'INVALID'}"]
        if not result["is_valid"]:
            lines.append("Invalid characters: " + ", ".join(result["invalid_characters"]))
            lines.append("")
            continue
        stats = result["statistics"]
        lines += [
            f"Length: {stats['sequence_length']}",
            f"A: {stats['adenine_count']}  C: {stats['cytosine_count']}  "
            f"G: {stats['guanine_count']}  T: {stats['thymine_count']}  "
            f"N: {stats['unknown_base_count']}",
            f"GC%: {stats['gc_percentage']:.2f}%",
            f"N%: {stats['unknown_base_percentage']:.2f}%",
            f"Complement: {result['complement']}",
            f"Reverse complement: {result['reverse_complement']}",
        ]
        if motif:
            lines.append(f"Motif: {motif}")
            if result["motif_matches"]:
                for match in result["motif_matches"]:
                    lines.append(f"  Strand {match['strand']}: "
                                 f"0-based={match['zero_based_position']}, "
                                 f"1-based={match['one_based_position']}")
            else:
                lines.append("  No matches found.")
        lines.append("")
    lines += ["OVERALL SUMMARY"]
    lines.append(f"Longest: {longest['identifier']} ({len(longest['sequence'])})"
                 if longest else "Longest: not available")
    lines.append(f"Shortest: {shortest['identifier']} ({len(shortest['sequence'])})"
                 if shortest else "Shortest: not available")
    with open(path, "w", encoding="utf-8") as report_file:
        report_file.write("\n".join(lines) + "\n")

def export_csv_report(path, results):
    columns = ["identifier","is_valid","sequence_length","adenine_count",
               "cytosine_count","guanine_count","thymine_count","unknown_base_count",
               "gc_percentage","unknown_base_percentage","invalid_characters"]
    with open(path, "w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=columns)
        writer.writeheader()
        for result in results:
            stats = result["statistics"] or {}
            writer.writerow({
                "identifier":result["identifier"], "is_valid":result["is_valid"],
                "sequence_length":stats.get("sequence_length",""),
                "adenine_count":stats.get("adenine_count",""),
                "cytosine_count":stats.get("cytosine_count",""),
                "guanine_count":stats.get("guanine_count",""),
                "thymine_count":stats.get("thymine_count",""),
                "unknown_base_count":stats.get("unknown_base_count",""),
                "gc_percentage":f"{stats['gc_percentage']:.2f}" if stats else "",
                "unknown_base_percentage":f"{stats['unknown_base_percentage']:.2f}" if stats else "",
                "invalid_characters":",".join(result["invalid_characters"]),
            })
