import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from _1_fasta_reader import read_fasta_file
from _2_validation import validate_dna_sequence
from _3_statistics_calculator import calculate_sequence_statistics, find_longest_and_shortest_sequences
from _4_sequence_operations import get_complement_sequence, get_reverse_complement_sequence
from motif_search import search_motif_on_both_strands
from report_generator import export_text_report, export_csv_report


def analyze_fasta_file(file_path, motif):
    records, warnings = read_fasta_file(file_path)
    results = []
    valid_records = []
    for record in records:
        validation = validate_dna_sequence(record["sequence"])
        result = {
            "identifier":record["identifier"], "sequence":record["sequence"],
            "is_valid":validation["is_valid"],
            "invalid_characters":validation["invalid_characters"],
            "statistics":None, "complement":None, "reverse_complement":None,
            "motif_matches":[],
        }
        if result["is_valid"]:
            result["statistics"] = calculate_sequence_statistics(record["sequence"])
            result["complement"] = get_complement_sequence(record["sequence"])
            result["reverse_complement"] = get_reverse_complement_sequence(record["sequence"])
            valid_records.append(record)
            if motif:
                result["motif_matches"] = search_motif_on_both_strands(record["sequence"], motif)
        results.append(result)
    longest, shortest = find_longest_and_shortest_sequences(valid_records)
    return results, warnings, longest, shortest


def run_application():
    window = tk.Tk()
    window.title("FASTA Sequence Analysis Toolkit")
    window.geometry("1050x730")
    window.minsize(850, 600)
    window.configure(bg="#f3f5f8")

    selected_file_path = tk.StringVar()
    motif_input = tk.StringVar()
    status_message = tk.StringVar(value="Choose a FASTA file to start.")
    summary_message = tk.StringVar(value="No analysis yet.")
    analysis_results = []
    file_warnings = []
    longest_record = None
    shortest_record = None

    style = ttk.Style()
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass
    style.configure("Treeview", rowheight=27, font=("Segoe UI", 10))
    style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

    main_frame = ttk.Frame(window, padding=16)
    main_frame.pack(fill="both", expand=True)
    tk.Label(main_frame, text="FASTA Sequence Analysis Toolkit",
             font=("Segoe UI", 19, "bold"), bg="#f3f5f8",
             fg="#183153").pack(anchor="w")
    tk.Label(main_frame, text="Analyze DNA files, inspect sequences, and export reports.",
             font=("Segoe UI", 10), bg="#f3f5f8", fg="#526176").pack(anchor="w", pady=(3, 14))

    file_frame = ttk.LabelFrame(main_frame, text="Input FASTA File", padding=10)
    file_frame.pack(fill="x", pady=(0, 10))
    ttk.Entry(file_frame, textvariable=selected_file_path).pack(side="left", fill="x", expand=True, padx=(0, 8))

    def browse_for_file():
        file_path = filedialog.askopenfilename(
            title="Choose a FASTA file",
            filetypes=[("FASTA files", "*.fasta *.fa *.fna *.fas"),
                       ("Text files", "*.txt"), ("All files", "*.*")]
        )
        if file_path:
            selected_file_path.set(file_path)
            status_message.set("File selected. Click Analyze FASTA.")

    ttk.Button(file_frame, text="Browse...", command=browse_for_file).pack(side="left")

    motif_frame = ttk.Frame(main_frame)
    motif_frame.pack(fill="x", pady=(0, 10))
    ttk.Label(motif_frame, text="Motif (optional):").pack(side="left")
    ttk.Entry(motif_frame, textvariable=motif_input, width=22).pack(side="left", padx=8)

    action_frame = ttk.Frame(main_frame)
    action_frame.pack(fill="x", pady=(0, 10))

    summary_frame = ttk.LabelFrame(main_frame, text="Analysis Summary", padding=10)
    summary_frame.pack(fill="x", pady=(0, 10))
    ttk.Label(summary_frame, textvariable=summary_message, justify="left").pack(anchor="w")

    table_frame = ttk.LabelFrame(main_frame, text="Sequence Results (select a row for details)", padding=8)
    table_frame.pack(fill="both", expand=True, pady=(0, 10))
    columns = ("identifier", "validation", "length", "gc", "n_percent")
    results_table = ttk.Treeview(table_frame, columns=columns, show="headings", height=8)
    headings = {"identifier":"Sequence ID", "validation":"Validation",
                "length":"Length", "gc":"GC%", "n_percent":"N%"}
    for column in columns:
        results_table.heading(column, text=headings[column])
        results_table.column(column, width=180 if column in ("identifier","validation") else 100,
                             anchor="center")
    table_scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=results_table.yview)
    results_table.configure(yscrollcommand=table_scrollbar.set)
    results_table.pack(side="left", fill="both", expand=True)
    table_scrollbar.pack(side="right", fill="y")

    details_frame = ttk.LabelFrame(main_frame, text="Selected Sequence Details", padding=8)
    details_frame.pack(fill="both", expand=True)
    details_box = tk.Text(details_frame, height=8, wrap="word",
                          font=("Consolas", 10), bg="white", relief="flat")
    details_box.pack(fill="both", expand=True)
    details_box.configure(state="disabled")

    def show_sequence_details(event=None):
        selected_rows = results_table.selection()
        if not selected_rows:
            return
        selected_identifier = results_table.item(selected_rows[0], "values")[0]
        selected_result = next((item for item in analysis_results
                                if item["identifier"] == selected_identifier), None)
        if selected_result is None:
            return
        details_box.configure(state="normal")
        details_box.delete("1.0", "end")
        details_box.insert("end", f"Sequence: {selected_result['identifier']}\n")
        details_box.insert("end", f"DNA: {selected_result['sequence']}\n")
        details_box.insert("end", f"Validation: {'VALID' if selected_result['is_valid'] else 'INVALID'}\n")
        if not selected_result["is_valid"]:
            details_box.insert("end", "Invalid characters: " +
                               ", ".join(selected_result["invalid_characters"]) + "\n")
        else:
            stats = selected_result["statistics"]
            details_box.insert("end", "\nSTATISTICS\n")
            details_box.insert("end", f"Length: {stats['sequence_length']}\n")
            details_box.insert("end", f"A: {stats['adenine_count']}  C: {stats['cytosine_count']}  "
                               f"G: {stats['guanine_count']}  T: {stats['thymine_count']}  "
                               f"N: {stats['unknown_base_count']}\n")
            details_box.insert("end", f"GC%: {stats['gc_percentage']:.2f}%\n")
            details_box.insert("end", f"N%: {stats['unknown_base_percentage']:.2f}%\n")
            details_box.insert("end", f"Complement: {selected_result['complement']}\n")
            details_box.insert("end", f"Reverse Complement: {selected_result['reverse_complement']}\n")
            if motif_input.get().strip():
                details_box.insert("end", "\nMOTIF MATCHES\n")
                if selected_result["motif_matches"]:
                    for match in selected_result["motif_matches"]:
                        details_box.insert("end", f"Strand {match['strand']} | "
                                           f"0-based: {match['zero_based_position']} | "
                                           f"1-based: {match['one_based_position']}\n")
                else:
                    details_box.insert("end", "No matches found.\n")
        details_box.configure(state="disabled")

    results_table.bind("<<TreeviewSelect>>", show_sequence_details)

    def analyze_selected_file():
        nonlocal analysis_results, file_warnings, longest_record, shortest_record
        file_path = selected_file_path.get().strip()
        motif = motif_input.get().strip().upper()
        if not file_path:
            messagebox.showwarning("Missing file", "Please choose a FASTA file first.")
            return
        if not os.path.isfile(file_path):
            messagebox.showerror("File not found", "The selected file does not exist.")
            return
        if motif and not validate_dna_sequence(motif)["is_valid"]:
            messagebox.showerror("Invalid motif", "Use only A, C, G, T, or N in the motif.")
            return
        try:
            analysis_results, file_warnings, longest_record, shortest_record = analyze_fasta_file(file_path, motif)
        except (OSError, UnicodeError, ValueError) as error:
            messagebox.showerror("Analysis error", str(error))
            return

        for row in results_table.get_children():
            results_table.delete(row)
        valid_count = sum(result["is_valid"] for result in analysis_results)
        invalid_count = len(analysis_results) - valid_count
        for result in analysis_results:
            if result["is_valid"]:
                stats = result["statistics"]
                row_values = (result["identifier"], "Valid", stats["sequence_length"],
                              f"{stats['gc_percentage']:.2f}%",
                              f"{stats['unknown_base_percentage']:.2f}%")
            else:
                invalid_text = ", ".join(result["invalid_characters"]) or "Empty sequence"
                row_values = (result["identifier"], f"Invalid: {invalid_text}", "-", "-", "-")
            results_table.insert("", "end", values=row_values)

        longest_text = (f"{longest_record['identifier']} ({len(longest_record['sequence'])} bases)"
                        if longest_record else "None")
        shortest_text = (f"{shortest_record['identifier']} ({len(shortest_record['sequence'])} bases)"
                         if shortest_record else "None")
        summary_message.set(f"Records: {len(analysis_results)}    Valid: {valid_count}    "
                            f"Invalid: {invalid_count}\nLongest: {longest_text}\nShortest: {shortest_text}")
        status_message.set("Analysis completed.")

    def export_reports():
        if not analysis_results:
            messagebox.showwarning("No results", "Analyze a FASTA file before exporting.")
            return
        output_folder = filedialog.askdirectory(title="Choose a folder for reports")
        if not output_folder:
            return
        motif = motif_input.get().strip().upper() or None
        text_path = os.path.join(output_folder, "analysis_report.txt")
        csv_path = os.path.join(output_folder, "sequence_summary.csv")
        try:
            export_text_report(text_path, selected_file_path.get(), analysis_results,
                               file_warnings, longest_record, shortest_record, motif)
            export_csv_report(csv_path, analysis_results)
        except OSError as error:
            messagebox.showerror("Export error", str(error))
            return
        status_message.set("TXT and CSV reports exported.")
        messagebox.showinfo("Export completed", f"Saved reports:\n{text_path}\n{csv_path}")

    def clear_results():
        nonlocal analysis_results
        analysis_results = []
        for row in results_table.get_children():
            results_table.delete(row)
        details_box.configure(state="normal")
        details_box.delete("1.0", "end")
        details_box.configure(state="disabled")
        summary_message.set("No analysis yet.")
        status_message.set("Choose a FASTA file to start.")

    ttk.Button(action_frame, text="Analyze FASTA", command=analyze_selected_file).pack(side="left", padx=(0, 8))
    ttk.Button(action_frame, text="Export TXT + CSV", command=export_reports).pack(side="left", padx=(0, 8))
    ttk.Button(action_frame, text="Clear Results", command=clear_results).pack(side="left")
    ttk.Label(main_frame, textvariable=status_message).pack(anchor="w", pady=(6, 0))

    window.mainloop()
