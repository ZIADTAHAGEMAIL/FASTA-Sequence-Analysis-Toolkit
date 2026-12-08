import tempfile
import unittest
from pathlib import Path
from fasta_reader import read_fasta_file
from validation import validate_dna_sequence
from statistics_calculator import calculate_sequence_statistics
from sequence_operations import get_complement_sequence, get_reverse_complement_sequence
from motif_search import find_all_motif_positions, search_motif_on_both_strands

class TestFastaToolkit(unittest.TestCase):
    def test_read_multiple_and_multiline_records(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.fasta"
            path.write_text(">Gene1\natgc\ncat\n>Gene2\nTTAA\n")
            records, warnings = read_fasta_file(str(path))
        self.assertEqual(records[0]["sequence"], "ATGCCAT")
        self.assertEqual(records[1]["identifier"], "Gene2")

    def test_invalid_symbols_are_reported(self):
        result = validate_dna_sequence("ATCGXYZ")
        self.assertFalse(result["is_valid"])
        self.assertEqual(result["invalid_characters"], ["X", "Y", "Z"])

    def test_statistics(self):
        stats = calculate_sequence_statistics("ATGCGCATTA")
        self.assertEqual(stats["sequence_length"], 10)
        self.assertEqual(stats["adenine_count"], 3)
        self.assertEqual(stats["cytosine_count"], 2)
        self.assertAlmostEqual(stats["gc_percentage"], 40.0)

    def test_n_percent(self):
        stats = calculate_sequence_statistics("GGCCNN")
        self.assertAlmostEqual(stats["gc_percentage"], 100.0)
        self.assertAlmostEqual(stats["unknown_base_percentage"], 100 / 3)

    def test_complement(self):
        self.assertEqual(get_complement_sequence("ATCG"), "TAGC")
        self.assertEqual(get_reverse_complement_sequence("ATCG"), "CGAT")

    def test_overlapping_motifs(self):
        self.assertEqual(find_all_motif_positions("AAAAA", "AAA"), [0, 1, 2])

    def test_both_strands(self):
        matches = search_motif_on_both_strands("ATGCCCAT", "ATG")
        self.assertTrue(any(match["strand"] == "+" for match in matches))
        self.assertTrue(any(match["strand"] == "-" for match in matches))

if __name__ == "__main__":
    unittest.main()
