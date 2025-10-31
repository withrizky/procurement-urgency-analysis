import pandas as pd
import numpy as np

def calculate_urgency(inventory, suppliers, purchase_orders, deliveries, usage_history, budget_plan, categories):
    """Menghitung skor urgensi per item berdasarkan berbagai faktor"""
    merged = inventory.merge(categories, on="category_id", how="left")
    merged = merged.merge(suppliers, on="supplier_id", how="left")

    purchase_summary = purchase_orders.groupby("item_id")["order_qty"].sum().reset_index(name="total_ordered")
    merged = merged.merge(purchase_summary, on="item_id", how="left")

    lead_time_summary = deliveries.groupby("supplier_id")["delivery_days"].mean().reset_index(name="avg_lead_time")
    merged = merged.merge(lead_time_summary, on="supplier_id", how="left")

    usage_summary = usage_history.groupby("item_id")["usage_qty"].mean().reset_index(name="avg_usage")
    merged = merged.merge(usage_summary, on="item_id", how="left")

    merged["stock_factor"] = (1 / (merged["stock_qty"] + 1)) * 100
    merged["lead_time_factor"] = merged["avg_lead_time"] / merged["avg_lead_time"].max()
    merged["reliability_factor"] = 1 - merged["on_time_delivery_rate"]
    merged["usage_factor"] = merged["avg_usage"] / merged["avg_usage"].max()

    merged["urgency_score"] = (
        merged["stock_factor"] * 0.4 +
        merged["lead_time_factor"] * 0.3 +
        merged["reliability_factor"] * 0.2 +
        merged["usage_factor"] * 0.1
    ) * merged["priority_weight"]

    merged["urgency_score"] = merged["urgency_score"] / merged["urgency_score"].max()
    merged["priority_level"] = pd.cut(
        merged["urgency_score"],
        bins=[0, 0.25, 0.5, 0.75, 1],
        labels=["Low", "Moderate", "High", "Critical"]
    )

    return merged[[
        "item_id", "item_name", "category_name", "supplier_name",
        "stock_qty", "avg_lead_time", "on_time_delivery_rate",
        "urgency_score", "priority_level"
    ]]

def supplier_performance(suppliers, deliveries, purchase_orders):
    """Analisis performa supplier dengan merge yang lebih aman"""

    # Pastikan semua kolom konsisten
    for df in [suppliers, deliveries, purchase_orders]:
        df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    # Merge deliveries dengan purchase_orders berdasarkan order_id
    merged = deliveries.merge(purchase_orders, on="order_id", how="left", suffixes=("_delivery", "_order"))

    # Normalisasi kolom supplier_id (karena bisa double)
    if "supplier_id_delivery" in merged.columns:
        merged["supplier_id"] = merged["supplier_id_delivery"]
    elif "supplier_id_order" in merged.columns:
        merged["supplier_id"] = merged["supplier_id_order"]

    # Pastikan kolom penting ada
    if "supplier_id" not in merged.columns:
        raise KeyError("supplier_id hilang setelah merge, periksa kolom di deliveries dan purchase_orders")

    # Gabungkan dengan tabel supplier
    merged = merged.merge(suppliers, on="supplier_id", how="left")

    # Hitung metrik performa supplier
    perf = merged.groupby("supplier_name").agg({
        "on_time": "mean",
        "delivery_days": "mean",
        "order_value": "sum",
        "reliability_score": "mean",
        "on_time_delivery_rate": "mean"
    }).reset_index()

    perf.rename(columns={
        "on_time": "on_time_rate",
        "delivery_days": "avg_delivery_days",
        "order_value": "total_value"
    }, inplace=True)

    # Hitung skor gabungan performa
    perf["performance_score"] = (
        (perf["on_time_rate"] * 0.4) +
        ((1 / (perf["avg_delivery_days"] + 1)) * 0.3) +
        (perf["reliability_score"] * 0.3)
    )

    return perf