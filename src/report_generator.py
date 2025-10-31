from pathlib import Path

def save_reports(urgency_df, supplier_df, output_dir: str):
    report_dir = Path(output_dir) / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)

    urgency_df.to_csv(report_dir / "urgency_report.csv", index=False)
    supplier_df.to_csv(report_dir / "supplier_performance.csv", index=False)

    summary_path = report_dir / "summary.txt"
    with open(summary_path, "w") as f:
        f.write("=== Procurement Summary Report ===\n\n")
        f.write(f"Total Items Analyzed: {len(urgency_df)}\n")
        f.write(f"Critical Items: {(urgency_df['priority_level'] == 'Critical').sum()}\n")
        f.write(f"High Items: {(urgency_df['priority_level'] == 'High').sum()}\n")
        f.write(f"Moderate Items: {(urgency_df['priority_level'] == 'Moderate').sum()}\n")
        f.write(f"Low Items: {(urgency_df['priority_level'] == 'Low').sum()}\n")
        f.write("\nSupplier Summary:\n")
        f.write(supplier_df.describe().to_string())
    print(f"[INFO] Laporan disimpan di: {report_dir}")
