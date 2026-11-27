# Portfolio Project Data — Digital Marketing Conversion Drivers Analysis

- **Category:** `data-analysis` (`Data Analytics`)
- **Accent Color:** `emerald`
- **Target Assets Folder:** `public/images/projects/digital_marketing_conversion_drivers/`
- **Required Local Images:** `banner.webp`, `slide01.webp` .. `slide15.webp`

## TypeScript Data (`ProjectCaseStudy`)

```typescript
{
  "id": "digital-marketing-conversion-drivers-analysis",
  "code": "PRO-68 // DA-05",
  "title": "Digital Marketing Conversion Drivers Analysis",
  "category": "data-analysis",
  "categoryLabel": "Data Analytics",
  "year": "2026",
  "status": "Completed",
  "accentColor": "emerald",
  "repoUrl": "https://github.com/weztcy/Digital-Marketing-Conversion-Drivers-Analysis",
  "license": "MIT License",
  "banner": "/images/projects/digital_marketing_conversion_drivers/banner.webp",
  "summary": "Statistical and Excel analysis of 8,000 digital marketing customers ($40.01M spend) revealing engagement and funnel conversion drivers.",
  "projectDescription": "End-to-end analysis of 8,000 customer records ($40.01M ad spend) across five channels and four campaign types. Combines Python statistical testing and logistic regression (ROC-AUC 0.799) with an interactive dark-mode Excel dashboard to pinpoint conversion drivers and CPA efficiency.",
  "architectureSummary": "Raw Campaign CSV -> Python Profiling, Cleaning & Feature Engineering -> Statistical & Logistic Regression Modeling -> Native Excel PivotTable Dashboard & 15-Slide Presentation",
  "techStack": [
    "Python",
    "Pandas",
    "NumPy",
    "SciPy",
    "Scikit-learn",
    "Microsoft Excel",
    "Canva"
  ],
  "telemetryMatrix": {
    "projectType": "Hybrid Statistical & Excel BI Study",
    "targetPlatform": "Microsoft Excel & Python Pipeline",
    "primaryDomain": "Digital Marketing Analytics",
    "architecturePipeline": "CSV -> Python Stats -> Excel Dashboard",
    "testingAndAudit": "Verified",
    "projectStatus": "Completed",
    "projectYear": "2026"
  },
  "dataAnalyticsProjectInfo": {
    "projectType": "Hybrid Statistical Analysis & Excel BI Dashboard",
    "developmentStatus": "Completed",
    "analysisYear": "2026",
    "dataDomain": "Digital Marketing & Conversion Optimization",
    "projectCategory": "Data Analytics"
  },
  "dataAnalyticsBusinessContext": "Marketing teams invested $40.01M across 8,000 customers spanning five acquisition channels and four funnel types. Despite an 87.65% conversion rate, 988 non-converting customers consumed $4.01M (10.02% of budget), creating an urgent need to rank true behavioral drivers and identify diminishing ad-spend returns.",
  "dataAnalyticsAnalyticalObjectives": [
    {
      "title": "Baseline Portfolio & CPA Assessment",
      "description": "Measure overall conversion rate, total advertising expenditure, average customer spend, and Cost per Conversion across all 8,000 records.",
      "targetMetric": "87.65% CVR & $5,705.58 CPA"
    },
    {
      "title": "Statistical Ranking of Conversion Drivers",
      "description": "Identify which behavioral, campaign, loyalty, or demographic attributes most strongly differentiate converted vs non-converted customers.",
      "targetMetric": "Point-Biserial r & Odds Ratio"
    },
    {
      "title": "Funnel & Channel Efficiency Comparison",
      "description": "Evaluate whether conversion rates and CPA differ significantly across five marketing channels and four campaign funnel types.",
      "targetMetric": "Chi-Square & Cramer's V"
    },
    {
      "title": "AdSpend Diminishing Returns Detection",
      "description": "Determine how conversion probability and CPA scale across spend tiers and isolate the threshold where marginal returns flatten.",
      "targetMetric": "Marginal CVR & CPA by Tier"
    },
    {
      "title": "Loyalty Threshold & Demographic Testing",
      "description": "Assess loyalty point activation thresholds, prior purchase history, and demographic neutrality across age, gender, and income.",
      "targetMetric": "Segment Lift & p-value"
    }
  ],
  "dataAnalyticsDatasetOverview": {
    "dataSource": "Digital Marketing Campaign Customer Dataset (digital_marketing_campaign_dataset.csv)",
    "dataPeriod": "2026 Cross-Sectional Snapshot",
    "recordsCount": "8,000 Records",
    "variablesCount": "20 Raw / 31 Transformed Variables",
    "description": "Customer-level flat table covering 8,000 unique CustomerIDs (8000-15999) with demographics, channel and campaign type metadata, AdSpend, CTR, website and email engagement metrics, loyalty points, and binary conversion outcomes."
  },
  "dataAnalyticsDataPreparation": [
    {
      "step": "01",
      "title": "Completeness & Range Validation",
      "description": "Audited all 160,000 cells confirming zero missing values, zero exact or CustomerID duplicates, zero negative numbers, and zero IQR outliers across continuous predictors.",
      "badge": "Quality Audit"
    },
    {
      "step": "02",
      "title": "Non-Destructive Anomaly Flagging",
      "description": "Trimmed categorical strings and preserved 1,777 rows with EmailClicks > EmailOpens and 149 rows with WebsiteVisits = 0 using binary audit flags rather than deleting records.",
      "badge": "Audit Flags"
    },
    {
      "step": "03",
      "title": "Constant Column Removal",
      "description": "Isolated and removed zero-variance masked columns AdvertisingPlatform (IsConfid) and AdvertisingTool (ToolConfid) from the transformed modeling table.",
      "badge": "Schema Pruning"
    },
    {
      "step": "04",
      "title": "Behavioral & Business Feature Engineering",
      "description": "Engineered 11 derived variables including composite EngagementScore (0-100), EngagementTier tertiles, AdSpendTier, LoyaltyTier, IncomeTier, AgeGroup, and safe ratio metrics.",
      "badge": "Feature Engineering"
    }
  ],
  "analyticalMethodology": {
    "summary": "A triangulated quantitative approach combining Excel PivotTable aggregations with non-parametric Mann-Whitney U and Welch's t-tests, Chi-Square independence tests with Cramer's V, and standardized Logistic Regression (ROC-AUC 0.7990) to rank associative conversion drivers.",
    "methods": [
      {
        "name": "Bivariate Group Comparison",
        "description": "Compared converted (n=7,012) and non-converted (n=988) profiles using Welch's independent t-test, Mann-Whitney U test, Cohen's d, and Point-Biserial correlation.",
        "badge": "Hypothesis Testing"
      },
      {
        "name": "Categorical Independence Analysis",
        "description": "Evaluated segment-level conversion differences across channels, campaign types, spend tiers, loyalty tiers, and demographics using Chi-Square and Cramer's V.",
        "badge": "Contingency Analysis"
      },
      {
        "name": "Standardized Logistic Regression",
        "description": "Fitted a z-score standardized multivariate classifier across 13 numeric features and categorical dummies (ROC-AUC 0.7990, Accuracy 89.44%) to rank odds ratios per SD.",
        "badge": "Multivariate Ranking"
      },
      {
        "name": "Dynamic PivotTable & COM Verification",
        "description": "Built 7 connected PivotTables with GETPIVOTDATA KPIs and 3 dark-mode Slicers in Excel, verified automatically for zero cell errors and exact slicer reactivity.",
        "badge": "BI Reconciliation"
      }
    ]
  },
  "analysisWorkflow": {
    "summary": "Ten-stage reproducible analytics pipeline progressing from business framing and quality auditing through statistical driver modeling, interactive Excel dashboarding, and executive presentation.",
    "steps": [
      {
        "stepNumber": "01",
        "phase": "Problem Framing",
        "title": "Business Understanding",
        "description": "Defined five strategic analytical questions, eight core KPIs, and cross-sectional observational boundaries for the $40.01M portfolio."
      },
      {
        "stepNumber": "02",
        "phase": "Schema Inspection",
        "title": "Data Understanding",
        "description": "Inventoried 8,000 customer rows across 20 columns, distinguishing modeled ConversionRate scores from actual binary Conversion outcomes."
      },
      {
        "stepNumber": "03",
        "phase": "Quality Audit",
        "title": "Data Profiling & Assessment",
        "description": "Verified 100% completeness and uniqueness while surfacing two constant masked columns and cross-column tracking anomalies."
      },
      {
        "stepNumber": "04",
        "phase": "Sanitization",
        "title": "Data Cleaning",
        "description": "Applied defensive string trimming and added Flag_EmailClicksGtOpens and Flag_ZeroVisitsWithOnSite while preserving all 8,000 rows."
      },
      {
        "stepNumber": "05",
        "phase": "Feature Engineering",
        "title": "Data Transformation",
        "description": "Dropped two constant columns and constructed 11 derived business segments and EngagementScore metrics into a 31-column table."
      },
      {
        "stepNumber": "06",
        "phase": "Exploration",
        "title": "Exploratory Data Analysis",
        "description": "Profiled univariate uniform distributions and surfaced early bivariate gaps in email engagement, funnel type, spend tiers, and loyalty."
      },
      {
        "stepNumber": "07",
        "phase": "Statistical Modeling",
        "title": "Driver & Hypothesis Analysis",
        "description": "Executed Welch, Mann-Whitney U, Chi-Square, and Logistic Regression (ROC-AUC 0.7990) to confirm behavioral dominance over demographics."
      },
      {
        "stepNumber": "08",
        "phase": "BI Engineering",
        "title": "Interactive Excel Dashboard",
        "description": "Built a single-page dark-mode Excel dashboard with 7 PivotTables, 3 Slicers, 5 KPI cards, 4 charts, and 2 reconciliation tables."
      },
      {
        "stepNumber": "09",
        "phase": "Synthesis",
        "title": "Business Insights & Recommendations",
        "description": "Translated statistical evidence into five prioritized operational recommendations with A/B test guardrails and target metrics."
      },
      {
        "stepNumber": "10",
        "phase": "Delivery",
        "title": "Executive Presentation",
        "description": "Authored and exported a 15-slide dark-mode Canva presentation in PPTX and PDF formats supported by automated validation scripts."
      }
    ]
  },
  "dataAnalyticsPresentationSlides": [
    {
      "slideNumber": 1,
      "title": "Cover Slide: Digital Marketing Conversion Drivers Analysis",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide01.webp"
    },
    {
      "slideNumber": 2,
      "title": "Executive Summary",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide02.webp"
    },
    {
      "slideNumber": 3,
      "title": "Business Context & Problem Statement",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide03.webp"
    },
    {
      "slideNumber": 4,
      "title": "Business Objectives & Analytical Questions",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide04.webp"
    },
    {
      "slideNumber": 5,
      "title": "Dataset Overview & Scope",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide05.webp"
    },
    {
      "slideNumber": 6,
      "title": "Data Quality & Preparation",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide06.webp"
    },
    {
      "slideNumber": 7,
      "title": "Analytical Methodology & Approach",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide07.webp"
    },
    {
      "slideNumber": 8,
      "title": "Overall Performance Overview",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide08.webp"
    },
    {
      "slideNumber": 9,
      "title": "Key Findings & Analysis I: Behavioral Engagement Drivers",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide09.webp"
    },
    {
      "slideNumber": 10,
      "title": "Key Findings & Analysis II: Campaign Intent & Diminishing Returns",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide10.webp"
    },
    {
      "slideNumber": 11,
      "title": "Key Findings & Analysis III: Loyalty Threshold & Channel Neutrality",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide11.webp"
    },
    {
      "slideNumber": 12,
      "title": "Business Insights & Implications",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide12.webp"
    },
    {
      "slideNumber": 13,
      "title": "Business Recommendations & Action Plan",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide13.webp"
    },
    {
      "slideNumber": 14,
      "title": "Conclusion & Next Steps",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide14.webp"
    },
    {
      "slideNumber": 15,
      "title": "Appendix: Supporting Information",
      "imageUrl": "/images/projects/digital_marketing_conversion_drivers/slide15.webp"
    }
  ],
  "dataAnalyticsKeyFindings": [
    {
      "metricValue": "+18.6 pp",
      "metricLabel": "Engagement Tier Lift",
      "title": "Behavioral Engagement Is the Top Conversion Driver",
      "description": "EngagementScore shows the strongest correlation (r = +0.2833, Cohen's d = +0.8978), lifting conversion from 76.45% in Low Engagement to 95.05% in High Engagement while reducing CPA from $6,494 to $5,290.",
      "impactTag": "Behavioral Intent"
    },
    {
      "metricValue": "93.36%",
      "metricLabel": "Conversion Campaign CVR",
      "title": "Conversion Campaigns Outperform All Funnel Stages",
      "description": "CampaignType = Conversion achieves 93.36% conversion and the lowest CPA ($5,312.06), exceeding Awareness (85.56%), Consideration (85.56%), and Retention (85.82%) by 7.5 to 7.8 percentage points.",
      "impactTag": "Funnel Efficiency"
    },
    {
      "metricValue": "+39.4%",
      "metricLabel": "CPA Surge Above $7.5K",
      "title": "Diminishing Returns Above $7,500 AdSpend",
      "description": "Spending above $7,500 absorbs $16.95M (42.36% of budget) yet adds only +0.24 pp conversion (92.42% vs 92.18% in $5K-$7.5K) while spiking CPA from $6,786 to $9,457.",
      "impactTag": "Budget Optimization"
    },
    {
      "metricValue": "+10.7 pp",
      "metricLabel": "Loyalty Threshold Lift",
      "title": "1,000-Point Loyalty Activation Threshold",
      "description": "Bronze customers (0-1K points) convert at 78.96% ($6,321 CPA), whereas Silver, Gold, and Platinum tiers stabilize at 89.64% to 90.26% once crossing 1,000 loyalty points.",
      "impactTag": "Customer Retention"
    },
    {
      "metricValue": "$4.01M",
      "metricLabel": "Non-Converting Spend",
      "title": "Demographic & Channel Neutrality Amid Spend Leakage",
      "description": "Channel (p = 0.594), Gender (p = 0.951), Age (p = 0.607), and Income (p = 0.645) show no significant conversion differences, while 63.56% of the 988 non-converters fall in Low Engagement.",
      "impactTag": "Targeting Precision"
    }
  ],
  "recommendationsAndConclusion": {
    "recommendations": [
      {
        "title": "Test and Enforce an AdSpend Cap at $7,500",
        "action": "Run a 30-60 day A/B holdout test capping per-customer spend at $5,000-$7,500 and reallocating excess funds from the $16.95M >$7.5K tier to reduce marginal CPA from $9,457 toward $6,786.",
        "priority": "HIGH"
      },
      {
        "title": "Prioritize Conversion Campaigns & Retargeting",
        "action": "Increase budget share for CampaignType = Conversion among engaged prospects and deploy automated retargeting flows from Awareness and Consideration audiences to push overall CPA below $5,500.",
        "priority": "HIGH"
      },
      {
        "title": "Activate Email CTA & On-Site Journeys for Low Engagement",
        "action": "Target the 2,667 Low Engagement customers with A/B-tested email CTAs and interactive landing content to boost EmailClicks and TimeOnSite, lifting conversion from 76.45% toward >85%.",
        "priority": "MEDIUM"
      },
      {
        "title": "Accelerate Bronze Users Past 1,000 Loyalty Points",
        "action": "Introduce post-first-purchase milestone bonus points for the 1,583 Bronze customers to bridge the 10.7 pp gap into Silver conversion levels (89.65%).",
        "priority": "MEDIUM"
      },
      {
        "title": "Retire Demographic-Only Targeting & Enrich Telemetry",
        "action": "Shift audience rules from demographics to behavioral intent signals and add CampaignDate, Revenue, and unmasked platform identifiers to enable future time-series and ROAS evaluation.",
        "priority": "STRATEGIC"
      }
    ],
    "conclusion": "Digital marketing conversion is driven primarily by behavioral engagement, conversion-focused campaign intent, and loyalty activation above 1,000 points rather than demographics or channel mix. Capping spend above $7,500 and prioritizing intent signals can cut CPA while sustaining volume."
  },
  "dataAnalyticsSupportingFiles": [
    {
      "name": "Digital_Marketing_Conversion_Drivers_Analysis.xlsx",
      "format": "XLSX"
    },
    {
      "name": "dashboard_excel_full-page.png",
      "format": "PNG"
    },
    {
      "name": "Digital Marketing Conversion Drivers Analysis.pptx",
      "format": "PPTX"
    },
    {
      "name": "Digital Marketing Conversion Drivers Analysis.pdf",
      "format": "PDF"
    },
    {
      "name": "run_analysis.py",
      "format": "PY"
    },
    {
      "name": "validate_metrics.py",
      "format": "PY"
    },
    {
      "name": "analysis_summary.json",
      "format": "JSON"
    },
    {
      "name": "digital_marketing_campaign_dataset.csv",
      "format": "CSV"
    },
    {
      "name": "digital_marketing_campaign_cleaned.csv",
      "format": "CSV"
    },
    {
      "name": "digital_marketing_campaign_transformed.csv",
      "format": "CSV"
    }
  ]
}
```
