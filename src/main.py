from loader import load_excel_data
from analyzer import calculate_urgency, supplier_performance
from visualizer import plot_priority_distribution, plot_supplier_performance
from report_generator import save_reports
from pathlib import Path

def main():
    data_path = Path(__file__).resolve().parents[1] / "data" / "procurement_data.xlsx"
    output_dir = Path(__file__).resolve().parents[1] / "output"

    # Load all sheets
    data = load_excel_data(data_path)
    print("[INFO] Sheet terbaca:", list(data.keys()))

    # Analisis utama
    urgency_df = calculate_urgency(
        data["inventory"],
        data["suppliers"],
        data["purchase_orders"],
        data["deliveries"],
        data["usage_history"],
        data["budget_plan"],
        data["categories"]
    )
    
    supplier_df = supplier_performance(
        data["suppliers"],
        data["deliveries"],
        data["purchase_orders"]
    )

    # Visualisasi
    plot_priority_distribution(urgency_df, output_dir / "images")
    plot_supplier_performance(supplier_df, output_dir / "images")

    # Simpan hasil
    save_reports(urgency_df, supplier_df, output_dir)

if __name__ == "__main__":
    main()
