import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def plot_priority_distribution(df, output_dir: str):
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(8, 5))
    sns.countplot(x="priority_level", data=df, palette="coolwarm", order=["Low", "Moderate", "High", "Critical"])
    plt.title("Distribusi Urgensi Item")
    plt.xlabel("Prioritas")
    plt.ylabel("Jumlah Item")
    plt.tight_layout()
    plt.savefig(Path(output_dir) / "priority_distribution.png")
    plt.close()

def plot_supplier_performance(df, output_dir: str):
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(10, 6))
    sns.barplot(x="supplier_name", y="on_time_rate", data=df, palette="Blues_d")
    plt.title("Kinerja Supplier Berdasarkan On-time Delivery")
    plt.xlabel("Supplier")
    plt.ylabel("On-Time Rate")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(Path(output_dir) / "supplier_performance.png")
    plt.close()
