"""
End-to-end analytical pipeline for:
Digital Marketing Conversion Drivers Analysis

Stages covered:
- Data Profiling & Quality Assessment
- Data Cleaning & Validation
- Data Transformation & Feature Engineering
- Exploratory Data Analysis (EDA) & Statistical Analysis
"""

import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score, accuracy_score

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "dataset" / "digital_marketing_campaign_dataset.csv"
CLEANED_PATH = ROOT / "dataset" / "digital_marketing_campaign_cleaned.csv"
TRANSFORMED_PATH = ROOT / "dataset" / "digital_marketing_campaign_transformed.csv"
SUMMARY_PATH = ROOT / "dataset" / "analysis_summary.json"


def iqr_outlier_stats(series: pd.Series) -> dict:
    q1 = float(series.quantile(0.25))
    q3 = float(series.quantile(0.75))
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    outliers = int(((series < lower) | (series > upper)).sum())
    return {
        "q1": q1,
        "q3": q3,
        "iqr": float(iqr),
        "lower_fence": float(lower),
        "upper_fence": float(upper),
        "outlier_count": outliers,
        "outlier_pct": round(outliers / len(series) * 100, 4),
    }


def cramers_v(ct: pd.DataFrame) -> float:
    chi2 = stats.chi2_contingency(ct)[0]
    n = ct.sum().sum()
    r, k = ct.shape
    denom = min(k - 1, r - 1)
    if denom == 0 or n == 0:
        return 0.0
    return float(np.sqrt(chi2 / (n * denom)))


def main() -> None:
    df_raw = pd.read_csv(RAW_PATH)
    n_rows, n_cols = df_raw.shape

    # 1. Profiling & Quality Assessment
    null_counts = df_raw.isnull().sum().to_dict()
    exact_dupes = int(df_raw.duplicated().sum())
    id_dupes = int(df_raw["CustomerID"].duplicated().sum())
    id_unique = int(df_raw["CustomerID"].nunique())

    num_cols = df_raw.select_dtypes(include=[np.number]).columns.tolist()
    cat_cols = df_raw.select_dtypes(exclude=[np.number]).columns.tolist()

    descriptive_stats = {}
    outlier_stats = {}
    for col in num_cols:
        s = df_raw[col]
        descriptive_stats[col] = {
            "count": int(s.count()),
            "mean": float(s.mean()),
            "std": float(s.std()),
            "min": float(s.min()),
            "p25": float(s.quantile(0.25)),
            "median": float(s.median()),
            "p75": float(s.quantile(0.75)),
            "max": float(s.max()),
            "skew": float(s.skew()),
        }
        outlier_stats[col] = iqr_outlier_stats(s)

    cat_distributions = {}
    for col in cat_cols:
        vc = df_raw[col].value_counts(dropna=False)
        cat_distributions[col] = {
            str(k): {"count": int(v), "pct": round(float(v) / n_rows * 100, 2)}
            for k, v in vc.items()
        }

    # Logical consistency checks
    zero_visits_positive_time = int(
        ((df_raw["WebsiteVisits"] == 0) & ((df_raw["TimeOnSite"] > 0) | (df_raw["PagesPerVisit"] > 0))).sum()
    )
    email_clicks_gt_opens = int((df_raw["EmailClicks"] > df_raw["EmailOpens"]).sum())
    zero_email_opens_positive_clicks = int(
        ((df_raw["EmailOpens"] == 0) & (df_raw["EmailClicks"] > 0)).sum()
    )
    negative_values = {col: int((df_raw[col] < 0).sum()) for col in num_cols}
    out_of_range_ctr = int(((df_raw["ClickThroughRate"] < 0) | (df_raw["ClickThroughRate"] > 1)).sum())
    out_of_range_cr = int(((df_raw["ConversionRate"] < 0) | (df_raw["ConversionRate"] > 1)).sum())
    constant_cols = [col for col in df_raw.columns if df_raw[col].nunique() <= 1]

    # 2. Data Cleaning
    # No missing values, no duplicates, no negative or impossible rate values.
    # AdvertisingPlatform and AdvertisingTool are constant masked placeholders ('IsConfid', 'ToolConfid').
    # Retain raw data intact; write cleaned version with explicit whitespace trimming on strings
    # and documented retention of edge-case behavioral records (e.g., EmailClicks > EmailOpens, WebsiteVisits == 0)
    # flagged rather than silently deleted, plus dropping zero-variance constant fields into a separate transformed model.
    df_clean = df_raw.copy()
    for col in cat_cols:
        df_clean[col] = df_clean[col].astype(str).str.strip()
    df_clean["Flag_EmailClicksGtOpens"] = (df_clean["EmailClicks"] > df_clean["EmailOpens"]).astype(int)
    df_clean["Flag_ZeroVisitsWithOnSite"] = (
        (df_clean["WebsiteVisits"] == 0) & ((df_clean["TimeOnSite"] > 0) | (df_clean["PagesPerVisit"] > 0))
    ).astype(int)
    df_clean.to_csv(CLEANED_PATH, index=False)

    # 3. Data Transformation & Feature Engineering
    df_tx = df_clean.drop(columns=["AdvertisingPlatform", "AdvertisingTool"]).copy()

    # Age groups
    df_tx["AgeGroup"] = pd.cut(
        df_tx["Age"],
        bins=[17, 29, 39, 49, 59, 100],
        labels=["18-29", "30-39", "40-49", "50-59", "60-69"],
    ).astype(str)

    # Income tiers (tertiles / business brackets)
    df_tx["IncomeTier"] = pd.cut(
        df_tx["Income"],
        bins=[0, 50000, 100000, 200000],
        labels=["Low (<50K)", "Middle (50K-100K)", "High (>100K)"],
    ).astype(str)

    # AdSpend tiers
    df_tx["AdSpendTier"] = pd.cut(
        df_tx["AdSpend"],
        bins=[0, 2500, 5000, 7500, 10000],
        labels=["Low (<2.5K)", "Medium (2.5K-5K)", "High (5K-7.5K)", "Very High (>7.5K)"],
    ).astype(str)

    # Loyalty tiers
    df_tx["LoyaltyTier"] = pd.cut(
        df_tx["LoyaltyPoints"],
        bins=[-1, 1000, 2500, 4000, 10000],
        labels=["Bronze (0-1K)", "Silver (1K-2.5K)", "Gold (2.5K-4K)", "Platinum (>4K)"],
    ).astype(str)

    # Engagement composite & derived metrics
    df_tx["TotalEmailInteractions"] = df_tx["EmailOpens"] + df_tx["EmailClicks"]
    df_tx["EmailClickToOpenRatio"] = np.where(
        df_tx["EmailOpens"] > 0, df_tx["EmailClicks"] / df_tx["EmailOpens"], np.nan
    )
    df_tx["TotalPageViewsEst"] = df_tx["WebsiteVisits"] * df_tx["PagesPerVisit"]
    df_tx["SpendPerVisit"] = np.where(
        df_tx["WebsiteVisits"] > 0, df_tx["AdSpend"] / df_tx["WebsiteVisits"], np.nan
    )
    df_tx["ConversionLabel"] = np.where(df_tx["Conversion"] == 1, "Converted", "Not Converted")

    # Engagement score (normalized 0-100 across key digital interaction metrics)
    eng_cols = ["ClickThroughRate", "WebsiteVisits", "PagesPerVisit", "TimeOnSite", "EmailOpens", "EmailClicks"]
    norm_df = pd.DataFrame()
    for c in eng_cols:
        c_min, c_max = df_tx[c].min(), df_tx[c].max()
        norm_df[c] = (df_tx[c] - c_min) / (c_max - c_min)
    df_tx["EngagementScore"] = (norm_df.mean(axis=1) * 100).round(2)
    df_tx["EngagementTier"] = pd.qcut(
        df_tx["EngagementScore"], q=3, labels=["Low Engagement", "Moderate Engagement", "High Engagement"]
    ).astype(str)

    df_tx.to_csv(TRANSFORMED_PATH, index=False)

    # 4. KPI & Group Analysis
    total_customers = int(len(df_tx))
    converted_count = int(df_tx["Conversion"].sum())
    not_converted_count = total_customers - converted_count
    actual_conv_rate_pct = round(converted_count / total_customers * 100, 2)
    total_ad_spend = float(df_tx["AdSpend"].sum())
    avg_ad_spend = float(df_tx["AdSpend"].mean())
    cpa_overall = total_ad_spend / converted_count
    spend_converted = float(df_tx.loc[df_tx["Conversion"] == 1, "AdSpend"].sum())
    spend_non_converted = float(df_tx.loc[df_tx["Conversion"] == 0, "AdSpend"].sum())

    # Numeric comparison by Conversion (0 vs 1)
    driver_tests = []
    compare_cols = [
        "Age",
        "Income",
        "AdSpend",
        "ClickThroughRate",
        "ConversionRate",
        "WebsiteVisits",
        "PagesPerVisit",
        "TimeOnSite",
        "SocialShares",
        "EmailOpens",
        "EmailClicks",
        "PreviousPurchases",
        "LoyaltyPoints",
        "EngagementScore",
        "TotalEmailInteractions",
        "TotalPageViewsEst",
    ]
    for col in compare_cols:
        g1 = df_tx.loc[df_tx["Conversion"] == 1, col]
        g0 = df_tx.loc[df_tx["Conversion"] == 0, col]
        m1, m0 = float(g1.mean()), float(g0.mean())
        med1, med0 = float(g1.median()), float(g0.median())
        t_stat, t_p = stats.ttest_ind(g1, g0, equal_var=False)
        u_stat, u_p = stats.mannwhitneyu(g1, g0, alternative="two-sided")
        r_pb, r_p = stats.pointbiserialr(df_tx["Conversion"], df_tx[col])
        pooled_sd = float(np.sqrt(((len(g1) - 1) * g1.var() + (len(g0) - 1) * g0.var()) / (len(g1) + len(g0) - 2)))
        cohens_d = (m1 - m0) / pooled_sd if pooled_sd > 0 else 0.0
        driver_tests.append(
            {
                "variable": col,
                "mean_converted": round(m1, 4),
                "mean_not_converted": round(m0, 4),
                "diff_mean": round(m1 - m0, 4),
                "pct_diff_vs_non_conv": round((m1 - m0) / m0 * 100, 2) if m0 != 0 else None,
                "median_converted": round(med1, 4),
                "median_not_converted": round(med0, 4),
                "cohens_d": round(float(cohens_d), 4),
                "point_biserial_r": round(float(r_pb), 4),
                "welch_t_p": float(t_p),
                "mann_whitney_p": float(u_p),
            }
        )
    driver_tests.sort(key=lambda x: abs(x["point_biserial_r"]), reverse=True)

    # Categorical breakdown & chi-square
    cat_breakdowns = {}
    for col in ["CampaignChannel", "CampaignType", "Gender", "AgeGroup", "IncomeTier", "AdSpendTier", "LoyaltyTier", "EngagementTier"]:
        ct = pd.crosstab(df_tx[col], df_tx["Conversion"])
        chi2, p_val, dof, _ = stats.chi2_contingency(ct)
        cv = cramers_v(ct)
        grp = (
            df_tx.groupby(col, observed=False)
            .agg(
                customers=("CustomerID", "count"),
                conversions=("Conversion", "sum"),
                conversion_pct=("Conversion", lambda s: round(s.mean() * 100, 2)),
                total_ad_spend=("AdSpend", "sum"),
                avg_ad_spend=("AdSpend", "mean"),
                avg_ctr=("ClickThroughRate", "mean"),
                avg_est_conv_rate=("ConversionRate", "mean"),
                avg_visits=("WebsiteVisits", "mean"),
                avg_time_on_site=("TimeOnSite", "mean"),
                avg_loyalty=("LoyaltyPoints", "mean"),
            )
            .reset_index()
        )
        grp["cpa"] = grp["total_ad_spend"] / grp["conversions"]
        grp["spend_share_pct"] = (grp["total_ad_spend"] / total_ad_spend * 100).round(2)
        grp["conversion_share_pct"] = (grp["conversions"] / converted_count * 100).round(2)
        cat_breakdowns[col] = {
            "chi2": round(float(chi2), 4),
            "p_value": float(p_val),
            "cramers_v": round(cv, 4),
            "rows": grp.round(4).to_dict(orient="records"),
        }

    # Cross-tab: CampaignChannel x CampaignType
    ch_type = (
        df_tx.groupby(["CampaignChannel", "CampaignType"], observed=False)
        .agg(
            customers=("CustomerID", "count"),
            conversions=("Conversion", "sum"),
            conversion_pct=("Conversion", lambda s: round(s.mean() * 100, 2)),
            total_ad_spend=("AdSpend", "sum"),
        )
        .reset_index()
    )
    ch_type["cpa"] = (ch_type["total_ad_spend"] / ch_type["conversions"]).round(2)

    # Logistic regression (standardized features for driver magnitude ranking)
    feature_cols = [
        "Age",
        "Income",
        "AdSpend",
        "ClickThroughRate",
        "ConversionRate",
        "WebsiteVisits",
        "PagesPerVisit",
        "TimeOnSite",
        "SocialShares",
        "EmailOpens",
        "EmailClicks",
        "PreviousPurchases",
        "LoyaltyPoints",
    ]
    X_num = df_tx[feature_cols]
    X_cat = pd.get_dummies(df_tx[["Gender", "CampaignChannel", "CampaignType"]], drop_first=True, dtype=float)
    X_all = pd.concat([X_num, X_cat], axis=1)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_all)
    clf = LogisticRegression(max_iter=1000, random_state=42)
    clf.fit(X_scaled, df_tx["Conversion"])
    probs = clf.predict_proba(X_scaled)[:, 1]
    preds = clf.predict(X_scaled)
    auc = float(roc_auc_score(df_tx["Conversion"], probs))
    acc = float(accuracy_score(df_tx["Conversion"], preds))

    coef_list = [
        {
            "feature": name,
            "std_log_odds": round(float(coef), 4),
            "odds_ratio_per_sd": round(float(np.exp(coef)), 4),
        }
        for name, coef in zip(X_all.columns, clf.coef_[0])
    ]
    coef_list.sort(key=lambda x: abs(x["std_log_odds"]), reverse=True)

    # Correlation matrix among numeric variables
    corr_matrix = df_tx[feature_cols + ["Conversion", "EngagementScore"]].corr().round(4).to_dict()

    summary = {
        "dataset": {
            "raw_file": str(RAW_PATH.relative_to(ROOT)),
            "cleaned_file": str(CLEANED_PATH.relative_to(ROOT)),
            "transformed_file": str(TRANSFORMED_PATH.relative_to(ROOT)),
            "rows": n_rows,
            "raw_columns": n_cols,
            "transformed_columns": int(df_tx.shape[1]),
        },
        "quality": {
            "null_counts": null_counts,
            "exact_duplicates": exact_dupes,
            "customer_id_duplicates": id_dupes,
            "customer_id_unique": id_unique,
            "constant_columns": constant_cols,
            "negative_values": negative_values,
            "out_of_range_ctr": out_of_range_ctr,
            "out_of_range_conversion_rate": out_of_range_cr,
            "zero_visits_with_onsite_activity": zero_visits_positive_time,
            "email_clicks_gt_email_opens": email_clicks_gt_opens,
            "zero_email_opens_positive_clicks": zero_email_opens_positive_clicks,
            "outlier_iqr": outlier_stats,
        },
        "descriptive_stats": descriptive_stats,
        "categorical_distributions": cat_distributions,
        "kpis": {
            "total_customers": total_customers,
            "converted_customers": converted_count,
            "not_converted_customers": not_converted_count,
            "actual_conversion_rate_pct": actual_conv_rate_pct,
            "total_ad_spend": round(total_ad_spend, 2),
            "avg_ad_spend": round(avg_ad_spend, 2),
            "overall_cpa": round(cpa_overall, 2),
            "spend_on_converted": round(spend_converted, 2),
            "spend_on_non_converted": round(spend_non_converted, 2),
            "non_converted_spend_pct": round(spend_non_converted / total_ad_spend * 100, 2),
            "avg_ctr_pct": round(float(df_tx["ClickThroughRate"].mean() * 100), 2),
            "avg_modeled_conv_rate_pct": round(float(df_tx["ConversionRate"].mean() * 100), 2),
            "avg_website_visits": round(float(df_tx["WebsiteVisits"].mean()), 2),
            "avg_pages_per_visit": round(float(df_tx["PagesPerVisit"].mean()), 2),
            "avg_time_on_site_min": round(float(df_tx["TimeOnSite"].mean()), 2),
            "avg_loyalty_points": round(float(df_tx["LoyaltyPoints"].mean()), 2),
            "avg_previous_purchases": round(float(df_tx["PreviousPurchases"].mean()), 2),
        },
        "driver_tests": driver_tests,
        "categorical_breakdowns": cat_breakdowns,
        "channel_x_type": ch_type.round(4).to_dict(orient="records"),
        "logistic_regression": {
            "roc_auc": round(auc, 4),
            "accuracy": round(acc, 4),
            "coefficients": coef_list,
        },
        "correlation_with_conversion": corr_matrix["Conversion"],
    }

    with open(SUMMARY_PATH, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("Analysis complete. Key KPIs:")
    print(json.dumps(summary["kpis"], indent=2))
    print("\nTop Driver Tests (by |point_biserial_r|):")
    for d in driver_tests[:10]:
        print(
            f"  {d['variable']:24s} r={d['point_biserial_r']:+.4f} d={d['cohens_d']:+.4f} "
            f"conv={d['mean_converted']:.2f} vs non={d['mean_not_converted']:.2f} p={d['mann_whitney_p']:.2e}"
        )
    print("\nLogistic Regression ROC-AUC:", summary["logistic_regression"]["roc_auc"])
    print("Top Logistic Coefficients:")
    for c in coef_list[:10]:
        print(f"  {c['feature']:30s} beta={c['std_log_odds']:+.4f} OR={c['odds_ratio_per_sd']:.4f}")
    print("\nChannel Breakdown:")
    for row in cat_breakdowns["CampaignChannel"]["rows"]:
        print(f"  {row['CampaignChannel']:14s} n={row['customers']} conv={row['conversion_pct']}% CPA={row['cpa']:.2f}")
    print("\nCampaignType Breakdown:")
    for row in cat_breakdowns["CampaignType"]["rows"]:
        print(f"  {row['CampaignType']:14s} n={row['customers']} conv={row['conversion_pct']}% CPA={row['cpa']:.2f}")


if __name__ == "__main__":
    main()
