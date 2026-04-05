"""
Report Generator Module
Generate automated summary reports
"""

import json
import pandas as pd
from datetime import datetime
from pathlib import Path


class ReportGenerator:
    """Generate comprehensive analytical reports"""
    
    def __init__(self, output_dir='reports'):
        """
        Initialize report generator
        
        Parameters:
        -----------
        output_dir : str
            Directory to save reports
        """
        self.output_dir = output_dir
        Path(output_dir).mkdir(exist_ok=True)
    
    def generate_summary_report(self, analysis_data, filename=None):
        """
        Generate HTML summary report
        
        Parameters:
        -----------
        analysis_data : dict
            Analysis results from EDAAnalyzer
        filename : str
            Output filename
        """
        if filename is None:
            filename = f"ecommerce_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        
        html_content = self._create_html_report(analysis_data)
        
        filepath = f"{self.output_dir}/{filename}"
        with open(filepath, 'w') as f:
            f.write(html_content)
        
        print(f"Report saved: {filepath}")
        return filepath
    
    def _create_html_report(self, data):
        """Create HTML report content"""
        html = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>E-Commerce Trend Analysis Report</title>
            <style>
                * {{
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                }}
                
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    padding: 20px;
                }}
                
                .container {{
                    max-width: 1200px;
                    margin: 0 auto;
                    background: white;
                    border-radius: 10px;
                    box-shadow: 0 10px 40px rgba(0,0,0,0.3);
                    padding: 40px;
                }}
                
                .header {{
                    border-bottom: 4px solid #667eea;
                    padding-bottom: 20px;
                    margin-bottom: 30px;
                }}
                
                .header h1 {{
                    color: #667eea;
                    font-size: 2.5em;
                    margin-bottom: 10px;
                }}
                
                .header p {{
                    color: #666;
                    font-size: 1.1em;
                }}
                
                .timestamp {{
                    text-align: right;
                    color: #999;
                    font-size: 0.9em;
                    margin-top: 10px;
                }}
                
                .section {{
                    margin-bottom: 40px;
                }}
                
                .section-title {{
                    color: #764ba2;
                    font-size: 1.8em;
                    margin-bottom: 20px;
                    padding-bottom: 10px;
                    border-left: 5px solid #667eea;
                    padding-left: 15px;
                }}
                
                .metric-grid {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                    gap: 20px;
                    margin-bottom: 20px;
                }}
                
                .metric-card {{
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 20px;
                    border-radius: 8px;
                    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
                    text-align: center;
                }}
                
                .metric-value {{
                    font-size: 2em;
                    font-weight: bold;
                    margin: 10px 0;
                }}
                
                .metric-label {{
                    font-size: 0.9em;
                    opacity: 0.9;
                }}
                
                .data-table {{
                    width: 100%;
                    border-collapse: collapse;
                    margin-top: 15px;
                    background: white;
                    border-radius: 8px;
                    overflow: hidden;
                    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                }}
                
                .data-table th {{
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 15px;
                    text-align: left;
                    font-weight: 600;
                }}
                
                .data-table td {{
                    padding: 12px 15px;
                    border-bottom: 1px solid #eee;
                }}
                
                .data-table tr:hover {{
                    background: #f5f5f5;
                }}
                
                .data-table tr:last-child td {{
                    border-bottom: none;
                }}
                
                .highlight {{
                    background: #fff3cd;
                    padding: 15px;
                    border-left: 4px solid #ffc107;
                    border-radius: 4px;
                    margin: 15px 0;
                }}
                
                .insight {{
                    background: #d1ecf1;
                    padding: 15px;
                    border-left: 4px solid #17a2b8;
                    border-radius: 4px;
                    margin: 15px 0;
                    color: #0c5460;
                }}
                
                .footer {{
                    text-align: center;
                    padding-top: 30px;
                    border-top: 2px solid #eee;
                    color: #999;
                    font-size: 0.9em;
                    margin-top: 40px;
                }}
                
                ul {{
                    margin-left: 20px;
                    margin-top: 10px;
                }}
                
                li {{
                    margin-bottom: 8px;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>📊 E-Commerce Trend Analysis Report</h1>
                    <p>Comprehensive Analysis of E-Commerce Transaction Data</p>
                    <div class="timestamp">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</div>
                </div>
                
                {self._generate_executive_summary(data)}
                {self._generate_revenue_analysis(data)}
                {self._generate_customer_analysis(data)}
                {self._generate_seasonal_analysis(data)}
                {self._generate_top_performers(data)}
                {self._generate_payment_analysis(data)}
                {self._generate_return_analysis(data)}
                
                <div class="footer">
                    <p>This report was automatically generated by the E-Commerce Trend Analyzer</p>
                    <p>For questions or more detailed analysis, please contact the analytics team.</p>
                </div>
            </div>
        </body>
        </html>
        """
        return html
    
    def _generate_executive_summary(self, data):
        """Generate executive summary section"""
        basic = data.get('basic_statistics', {})
        revenue = data.get('revenue_analysis', {})
        
        html = f"""
        <div class="section">
            <h2 class="section-title">📈 Executive Summary</h2>
            
            <div class="metric-grid">
                <div class="metric-card">
                    <div class="metric-label">Total Transactions</div>
                    <div class="metric-value">{basic.get('total_transactions', 'N/A'):,}</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Total Revenue</div>
                    <div class="metric-value">${revenue.get('total_revenue', 0):,.2f}</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Average Order Value</div>
                    <div class="metric-value">${revenue.get('average_order_value', 0):.2f}</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Date Range</div>
                    <div class="metric-value">{basic.get('date_range', {}).get('duration_days', 0)} days</div>
                </div>
            </div>
            
            <div class="insight">
                <strong>Key Insight:</strong> The data spans {basic.get('date_range', {}).get('duration_days', 0)} days with an average order value of ${revenue.get('average_order_value', 0):.2f}.
            </div>
        </div>
        """
        return html
    
    def _generate_revenue_analysis(self, data):
        """Generate revenue analysis section"""
        revenue = data.get('revenue_analysis', {})
        
        html = """<div class="section">
                    <h2 class="section-title">💰 Revenue Analysis</h2>
                    <table class="data-table">
                        <thead>
                            <tr>
                                <th>Metric</th>
                                <th>Value</th>
                            </tr>
                        </thead>
                        <tbody>
        """
        
        html += f"<tr><td>Total Revenue</td><td>${revenue.get('total_revenue', 0):,.2f}</td></tr>"
        html += f"<tr><td>Average Order Value</td><td>${revenue.get('average_order_value', 0):.2f}</td></tr>"
        html += f"<tr><td>Median Order Value</td><td>${revenue.get('median_order_value', 0):.2f}</td></tr>"
        html += f"<tr><td>Standard Deviation</td><td>${revenue.get('std_deviation', 0):.2f}</td></tr>"
        
        html += """</tbody>
                    </table>
                    </div>
        """
        return html
    
    def _generate_customer_analysis(self, data):
        """Generate customer analysis section"""
        customer = data.get('customer_behavior', {})
        
        html = f"""
        <div class="section">
            <h2 class="section-title">👥 Customer Analysis</h2>
            
            <div class="metric-grid">
                <div class="metric-card">
                    <div class="metric-label">Total Customers</div>
                    <div class="metric-value">{customer.get('total_customers', 0):,}</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Avg Purchases/Customer</div>
                    <div class="metric-value">{customer.get('avg_purchases_per_customer', 0):.2f}</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Avg Customer LTV</div>
                    <div class="metric-value">${customer.get('avg_customer_lifetime_value', 0):.2f}</div>
                </div>
            </div>
        </div>
        """
        return html
    
    def _generate_seasonal_analysis(self, data):
        """Generate seasonal analysis section"""
        seasonal = data.get('seasonal_trends', {})
        
        html = f"""
        <div class="section">
            <h2 class="section-title">📅 Seasonal Trends</h2>
            
            <div class="highlight">
                <strong>Peak Month:</strong> Month {seasonal.get('peak_month', 'N/A')}<br>
                <strong>Peak Quarter:</strong> Q{seasonal.get('peak_quarter', 'N/A')}
            </div>
            
            <h3 style="margin-top: 20px; color: #764ba2;">Monthly Trends</h3>
            <table class="data-table">
                <thead>
                    <tr>
                        <th>Month</th>
                        <th>Transactions</th>
                        <th>Revenue</th>
                        <th>Quantity</th>
                    </tr>
                </thead>
                <tbody>
        """
        
        monthly = seasonal.get('monthly_trends', {})
        for month, values in monthly.items():
            if isinstance(values, dict):
                html += f"""<tr>
                            <td>Month {month}</td>
                            <td>{values.get('total_transactions', {'total_transactions': 0}).get('total_transactions', 0 if isinstance(values.get('total_transactions'), dict) else values.get('total_transactions', 0))}</td>
                            <td>${values.get('total_revenue', 0)}</td>
                            <td>{values.get('total_quantity', 0)}</td>
                        </tr>"""
        
        html += """</tbody>
                    </table>
                    </div>
        """
        return html
    
    def _generate_top_performers(self, data):
        """Generate top performers section"""
        top = data.get('top_performers', {})
        
        html = """
        <div class="section">
            <h2 class="section-title">🏆 Top Performers</h2>
            
            <h3 style="color: #764ba2; margin-top: 20px;">Top Categories</h3>
            <table class="data-table">
                <thead>
                    <tr>
                        <th>Category</th>
                        <th>Transactions</th>
                        <th>Revenue</th>
                        <th>Quantity Sold</th>
                    </tr>
                </thead>
                <tbody>
        """
        
        categories = top.get('top_categories', {})
        for cat, values in categories.items():
            html += f"""<tr>
                        <td>{cat}</td>
                        <td>{list(values.get('transactions', {{}, {{}}).values())[0] if values.get('transactions') else 0}</td>
                        <td>${list(values.get('revenue', {{}, {{}}).values())[0] if values.get('revenue') else 0}</td>
                        <td>{list(values.get('quantity_sold', {{}, {{}}).values())[0] if values.get('quantity_sold') else 0}</td>
                    </tr>"""
        
        html += """</tbody>
                    </table>
                    </div>
        """
        return html
    
    def _generate_payment_analysis(self, data):
        """Generate payment analysis section"""
        payment = data.get('payment_patterns', {})
        
        html = """
        <div class="section">
            <h2 class="section-title">💳 Payment Methods</h2>
            <table class="data-table">
                <thead>
                    <tr>
                        <th>Payment Method</th>
                        <th>Transactions</th>
                        <th>Revenue</th>
                        <th>Success Rate (%)</th>
                    </tr>
                </thead>
                <tbody>
        """
        
        for method, values in payment.items():
            html += f"""<tr>
                        <td>{method}</td>
                        <td>{list(values.get('total_transactions', {}).values())[0] if values.get('total_transactions') else 0}</td>
                        <td>${list(values.get('revenue', {}).values())[0] if values.get('revenue') else 0}</td>
                        <td>{list(values.get('success_rate', {}).values())[0] if values.get('success_rate') else 0}%</td>
                    </tr>"""
        
        html += """</tbody>
                    </table>
                    </div>
        """
        return html
    
    def _generate_return_analysis(self, data):
        """Generate return analysis section"""
        returns = data.get('returns_refunds', {})
        
        html = f"""
        <div class="section">
            <h2 class="section-title">📦 Returns & Refunds</h2>
            
            <div class="metric-grid">
                <div class="metric-card">
                    <div class="metric-label">Return Rate</div>
                    <div class="metric-value">{returns.get('total_return_rate_%', 0):.2f}%</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Refund Rate</div>
                    <div class="metric-value">{returns.get('total_refund_rate_%', 0):.2f}%</div>
                </div>
            </div>
        </div>
        """
        return html
    
    def generate_json_report(self, analysis_data, filename=None):
        """Generate JSON report"""
        if filename is None:
            filename = f"ecommerce_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        filepath = f"{self.output_dir}/{filename}"
        
        # Convert numpy types to native Python types
        def convert_types(obj):
            if isinstance(obj, dict):
                return {k: convert_types(v) for k, v in obj.items()}
            elif isinstance(obj, (list, tuple)):
                return [convert_types(item) for item in obj]
            elif hasattr(obj, 'item'):  # numpy types
                return obj.item()
            else:
                return obj
        
        clean_data = convert_types(analysis_data)
        
        with open(filepath, 'w') as f:
            json.dump(clean_data, f, indent=2, default=str)
        
        print(f"JSON report saved: {filepath}")
        return filepath
