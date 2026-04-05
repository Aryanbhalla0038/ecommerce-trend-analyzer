"""
Main Script - E-Commerce Trend Analyzer
Complete workflow for e-commerce data analysis
"""

import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from data_loader import DataLoader
from eda_analysis import EDAAnalyzer
from trend_analyzer import TrendAnalyzer
from churn_predictor import ChurnPredictor
from visualizations import EcommerceVisualizer
from report_generator import ReportGenerator


def main():
    """Main execution function"""
    
    print("=" * 80)
    print("E-COMMERCE TREND ANALYZER")
    print("=" * 80)
    
    # Create necessary directories
    Path('data').mkdir(exist_ok=True)
    Path('reports').mkdir(exist_ok=True)
    Path('visualizations').mkdir(exist_ok=True)
    
    # ===== STEP 1: DATA LOADING =====
    print("\n[1/6] Loading e-commerce data...")
    loader = DataLoader()
    df = loader.generate_sample_data(n_records=500000, seed=42)
    
    # Save sample data
    loader.save_to_csv('data/ecommerce_transactions.csv')
    
    # Print data summary
    summary = loader.get_data_summary()
    print(f"✓ Data loaded: {summary['total_records']:,} transactions")
    print(f"  - Date range: {summary['date_range'][0].date()} to {summary['date_range'][1].date()}")
    print(f"  - Unique customers: {summary['unique_customers']:,}")
    print(f"  - Total revenue: ${summary['total_revenue']:,.2f}")
    print(f"  - Average order value: ${summary['average_order_value']:.2f}")
    
    # ===== STEP 2: EXPLORATORY DATA ANALYSIS =====
    print("\n[2/6] Performing Exploratory Data Analysis...")
    eda = EDAAnalyzer(df)
    eda_report = eda.get_comprehensive_report()
    print("✓ EDA completed")
    print(f"  - Peak month: {eda_report['seasonal_trends']['peak_month']}")
    print(f"  - Total return rate: {eda_report['returns_refunds']['total_return_rate_%']:.2f}%")
    print(f"  - Total refund rate: {eda_report['returns_refunds']['total_refund_rate_%']:.2f}%")
    
    # ===== STEP 3: TREND ANALYSIS =====
    print("\n[3/6] Analyzing trends...")
    trend_analyzer = TrendAnalyzer(df)
    growth_rate = trend_analyzer.calculate_growth_rate('monthly')
    print("✓ Trend analysis completed")
    print(f"  - Average monthly growth: {growth_rate['average_growth']:.2f}%")
    print(f"  - Trend direction: {growth_rate['current_trend']}")
    
    # ===== STEP 4: CHURN ANALYSIS =====
    print("\n[4/6] Analyzing customer churn indicators...")
    churn_predictor = ChurnPredictor(df)
    churn_summary = churn_predictor.get_churn_summary()
    print("✓ Churn analysis completed")
    print(f"  - At-risk customers: {churn_summary['at_risk_customers']['total_at_risk_customers']}")
    print(f"  - Risk percentage: {churn_summary['at_risk_customers']['at_risk_percentage']:.2f}%")
    print(f"  - Churn rate: {churn_summary['churn_rate']['churn_rate_%']:.2f}%")
    
    # ===== STEP 5: GENERATE VISUALIZATIONS =====
    print("\n[5/6] Generating visualizations...")
    visualizer = EcommerceVisualizer(df, output_dir='visualizations')
    visualizer.create_dashboard()
    print("✓ Visualizations created (9 charts)")
    
    # ===== STEP 6: GENERATE REPORTS =====
    print("\n[6/6] Generating automated reports...")
    report_gen = ReportGenerator(output_dir='reports')
    
    # HTML Report
    html_report = report_gen.generate_summary_report(eda_report)
    
    # JSON Report
    json_report = report_gen.generate_json_report(eda_report)
    
    print("✓ Reports generated")
    
    # ===== SUMMARY =====
    print("\n" + "=" * 80)
    print("ANALYSIS SUMMARY")
    print("=" * 80)
    
    print("\n📊 Key Metrics:")
    print(f"  Total Transactions: {summary['total_records']:,}")
    print(f"  Total Revenue: ${summary['total_revenue']:,.2f}")
    print(f"  Average Order Value: ${summary['average_order_value']:.2f}")
    print(f"  Unique Customers: {summary['unique_customers']:,}")
    print(f"  Analysis Period: {(summary['date_range'][1] - summary['date_range'][0]).days} days")
    
    print("\n📈 Revenue Insights:")
    rev = eda_report['revenue_analysis']
    print(f"  Top Category: {list(rev['revenue_by_category'].keys())[0] if rev['revenue_by_category'] else 'N/A'}")
    print(f"  Avg Order Value by Category: {list(rev['average_order_by_category'].values())[0] if rev['average_order_by_category'] else 'N/A'}")
    
    print("\n👥 Customer Insights:")
    cust = eda_report['customer_behavior']
    print(f"  Total Customers: {cust['total_customers']:,}")
    print(f"  Avg Purchases per Customer: {cust['avg_purchases_per_customer']:.2f}")
    print(f"  Avg Customer LTV: ${cust['avg_customer_lifetime_value']:.2f}")
    
    print("\n📅 Seasonal Patterns:")
    print(f"  Peak Month: {eda_report['seasonal_trends']['peak_month']}")
    print(f"  Peak Quarter: Q{eda_report['seasonal_trends']['peak_quarter']}")
    
    print("\n⚠️  Risk Indicators:")
    print(f"  Return Rate: {eda_report['returns_refunds']['total_return_rate_%']:.2f}%")
    print(f"  Refund Rate: {eda_report['returns_refunds']['total_refund_rate_%']:.2f}%")
    print(f"  Churn Rate: {churn_summary['churn_rate']['churn_rate_%']:.2f}%")
    print(f"  At-Risk Customers: {churn_summary['at_risk_customers']['total_at_risk_customers']} ({churn_summary['at_risk_customers']['at_risk_percentage']:.2f}%)")
    
    print("\n📁 Output Files:")
    print(f"  - Data: data/ecommerce_transactions.csv")
    print(f"  - HTML Report: {html_report}")
    print(f"  - JSON Report: {json_report}")
    print(f"  - Visualizations: 9 charts in visualizations/ folder")
    
    print("\n" + "=" * 80)
    print("✅ ANALYSIS COMPLETE!")
    print("=" * 80)


if __name__ == "__main__":
    main()
