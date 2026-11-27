"""
Reproducibility and reconciliation validation script for:
Digital Marketing Conversion Drivers Analysis
"""

import json
from pathlib import Path
import pandas as pd
import win32com.client as win32

ROOT = Path(__file__).resolve().parent.parent
RAW_CSV = ROOT / "dataset" / "digital_marketing_campaign_dataset.csv"
CLEAN_CSV = ROOT / "dataset" / "digital_marketing_campaign_cleaned.csv"
TX_CSV = ROOT / "dataset" / "digital_marketing_campaign_transformed.csv"
SUMMARY_JSON = ROOT / "dataset" / "analysis_summary.json"
EXCEL_FILE = ROOT / "dashboard" / "excel" / "Digital_Marketing_Conversion_Drivers_Analysis.xlsx"


def main() -> None:
    df_raw = pd.read_csv(RAW_CSV)
    df_clean = pd.read_csv(CLEAN_CSV)
    df_tx = pd.read_csv(TX_CSV)
    with open(SUMMARY_JSON, "r", encoding="utf-8") as f:
        summary = json.load(f)

    assert len(df_raw) == len(df_clean) == len(df_tx) == 8000, "Row count mismatch"
    assert int(df_raw["Conversion"].sum()) == int(df_tx["Conversion"].sum()) == 7012
    assert abs(df_raw["AdSpend"].sum() - df_tx["AdSpend"].sum()) < 1e-6

    xl = win32.gencache.EnsureDispatch("Excel.Application")
    xl.Visible = False
    xl.DisplayAlerts = False
    try:
        wb = xl.Workbooks.Open(str(EXCEL_FILE), ReadOnly=True)
        ws_dash = wb.Worksheets("Dashboard")
        ws_model = wb.Worksheets("Analysis_Model")

        # Check Dashboard KPI cells (B13, F13, K13, P13, U13)
        kpi_total = float(ws_dash.Range("B13").Value)
        kpi_conv_rate = float(ws_dash.Range("F13").Value)
        kpi_spend = float(ws_dash.Range("K13").Value)
        kpi_cpa = float(ws_dash.Range("P13").Value)
        kpi_eng = float(ws_dash.Range("U13").Value)

        assert int(round(kpi_total)) == summary["kpis"]["total_customers"]
        assert abs(kpi_conv_rate * 100 - summary["kpis"]["actual_conversion_rate_pct"]) < 0.01
        assert abs(kpi_spend - summary["kpis"]["total_ad_spend"]) < 0.1
        assert abs(kpi_cpa - summary["kpis"]["overall_cpa"]) < 0.1
        assert abs(kpi_eng - float(df_tx["EngagementScore"].mean())) < 0.01

        # Check zero Excel error values across Dashboard & Analysis_Model
        for ws in (ws_dash, ws_model):
            used = ws.UsedRange.Value
            if used:
                for row in used:
                    if isinstance(row, tuple):
                        for val in row:
                            if isinstance(val, str) and val.startswith("#"):
                                raise AssertionError(f"Excel error found in {ws.Name}: {val}")

        # Verify Slicer reactivity: filter CampaignType -> Conversion only
        sc_type = wb.SlicerCaches("Slicer_CampaignType")
        for item in sc_type.SlicerItems:
            item.Selected = (item.Name == "Conversion")
        xl.CalculateUntilAsyncQueriesDone()
        filtered_total = int(round(float(ws_dash.Range("B13").Value)))
        filtered_rate = round(float(ws_dash.Range("F13").Value) * 100, 2)
        filtered_cpa = round(float(ws_dash.Range("P13").Value), 2)
        assert filtered_total == 2077, f"Expected 2077, got {filtered_total}"
        assert filtered_rate == 93.36, f"Expected 93.36, got {filtered_rate}"
        assert abs(filtered_cpa - 5312.06) < 0.05, f"Expected 5312.06, got {filtered_cpa}"

        wb.Close(SaveChanges=False)
        print("VALIDATION PASSED:")
        print(f"  Unfiltered KPI -> Total={int(kpi_total)}, ConvRate={kpi_conv_rate*100:.2f}%, Spend=${kpi_spend:,.2f}, CPA=${kpi_cpa:,.2f}, Eng={kpi_eng:.2f}")
        print(f"  Slicer Test (CampaignType='Conversion') -> Total={filtered_total}, ConvRate={filtered_rate}%, CPA=${filtered_cpa:,.2f}")
    finally:
        xl.Quit()


if __name__ == "__main__":
    main()
