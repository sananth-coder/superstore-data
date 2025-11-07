from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 14)
        self.cell(0, 10, "SANANTH GUNDALA", ln=True, align="C")
        self.set_font("Helvetica", "", 10)
        self.cell(0, 8, "+1 (572) 208-2091 | sananthg00@gmail.com", ln=True, align="C")
        self.ln(5)

pdf = PDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.set_font("Helvetica", "", 11)

resume_text = """SUMMARY
Sr. Data Analyst / Data Engineer with 5+ years of experience designing, analyzing, and managing large-scale data platforms for business intelligence and analytics. Expert in Python, SQL, Spark, and Snowflake, with a strong background in data modeling, ETL/ELT pipelines, data quality management, and BI visualization. Proven record of delivering data-driven insights, building self-service analytics solutions, and ensuring data governance and security compliance on AWS. Adept at translating business requirements into analytical solutions that drive measurable outcomes.

PROFESSIONAL EXPERIENCE
Principal Financial – USA
Sr. Data Analyst / Data Engineer | Feb 2025 – Present
• Built data-driven analytical solutions using Python, SQL, and AWS Glue, reducing data latency from minutes to <5 seconds across 2M+ accounts.
• Developed real-time streaming pipelines with Apache Kafka and Spark, integrating structured/unstructured data from Oracle and SQL Server.
• Created automated self-service frameworks enabling business teams to explore datasets independently, reducing dependency on engineering teams by 40%.
• Designed and deployed Snowflake data warehouse models for BI and advanced analytics.
• Partnered with product teams to design BI dashboards and data visualizations for executive reporting using Tableau and QuickSight.
• Conducted exploratory data analysis (EDA) to identify cost optimization opportunities, improving financial efficiency by 18%.
• Developed tools to monitor data quality, lineage, and metadata, ensuring regulatory compliance (FINRA, SEC).
• Implemented data governance frameworks and access controls using AWS IAM and OAuth 2.0/JWT.
• Automated data validation and integrity checks, reducing data quality incidents by 30%.

Cognizant – India
Data Analyst / Data Engineer | Apr 2022 – Dec 2022
• Designed star/snowflake data models for a customer analytics warehouse serving 50K+ users.
• Created ETL workflows using SQL, Python, and Azure Data Factory integrating multiple banking data sources.
• Built BI dashboards visualizing performance KPIs, improving executive decision-making speed by 25%.
• Implemented data quality checks and reconciliation tools ensuring 99% data accuracy in financial reporting.
• Collaborated in Agile teams to deliver end-to-end analytics solutions two sprints ahead of schedule.

Virtusa IT – India
Data Analyst (Software Engineer – Data Focus) | Jan 2019 – Mar 2022
• Developed and optimized SQL Server data warehouse and ETL processes for insurance claim analytics.
• Improved report generation performance by 93% through query tuning, schema optimization, and indexing.
• Integrated multiple data sources (REST/SOAP APIs) for fraud detection, enhancing analytical accuracy by 40%.
• Created internal BI dashboards using React.js and Power BI for operational analytics.
• Authored detailed metadata, lineage, and data documentation, improving transparency and audit readiness.

EDUCATION
Master of Science (M.S.) in Computer Science – University of Central Oklahoma, Edmond, OK
Bachelor of Technology (B.Tech) in Computer Science – Gopalan College of Engineering, India

TECHNICAL SKILLS
Data Analytics & BI: Business Intelligence, Data Visualization (Tableau, Power BI, QuickSight), KPI Dashboards, Data Storytelling, Analytical Modeling
Languages & Tools: Python, R, SQL, PySpark, Apache Spark, Pandas, NumPy
Data Platforms: Snowflake, AWS (S3, Glue, Redshift, Lambda, RDS, EMR), Azure (Data Factory, Synapse Analytics)
Data Management: Data Governance, Data Quality Management, Metadata & Lineage Tracking, Data Cataloging, Informatica DQ
Database & Modeling: Oracle, PostgreSQL, SQL Server, Dimensional Modeling (Star/Snowflake), ETL/ELT Design
Methodologies: Agile, Lean, Six Sigma, CI/CD (Jenkins, Docker), Git
Domains: Banking, Financial Services, Insurance, Regulatory Compliance (FINRA, SEC)
"""

pdf.multi_cell(0, 7, resume_text)
pdf.output("Sananth_Gundala_Sr_Data_Analyst_CapitalOne.pdf")
print("PDF generated successfully!")
