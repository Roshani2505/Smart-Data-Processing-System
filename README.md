# Smart Data Processing & Automation System

A Python-based web application designed to automate data processing, cleaning, analysis, database management, and Excel report generation.

## Project Overview

The Smart Data Processing & Automation System provides a centralized platform where users can upload datasets, clean data, analyze sales performance, store processed records in MySQL, and generate downloadable Excel reports.

The application uses Streamlit to provide an interactive and user-friendly interface.

## Features

- **Data Upload:** Upload CSV and Excel datasets.
- **Data Preview:** View uploaded records and dataset information.
- **Automated Data Cleaning:** Handle missing values and remove duplicate records.
- **Data Validation:** Identify invalid records and data inconsistencies.
- **MySQL Integration:** Store cleaned records in a MySQL database.
- **Sales Analysis:** Calculate total orders, revenue, and average order value.
- **Data Visualization:** Display region-wise and product-wise sales charts.
- **Excel Report Generation:** Generate formatted Excel reports containing four worksheets.
- **Report Download:** Download generated reports directly from the application.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Pandas | Data processing and manipulation |
| MySQL | Database management |
| MySQL Connector | Python-MySQL connectivity |
| OpenPyXL | Excel report generation |
| VS Code | Development environment |

## Project Structure

```text
Smart_Data_Processing_System/
│
├── data/
│   └── sales_data.csv
│
├── processed_data/
│   ├── cleaned_sales_data.csv
│   └── sales_report.xlsx
│
├── app.py
├── data_processor.py
├── data_analysis.py
├── database.py
├── fetch_data.py
├── report_generator.py
├── test_data.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Roshani2505/Smart-Data-Processing-System.git
```

### 2. Navigate to the Project Folder

```bash
cd Smart_Data_Processing_System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## MySQL Database Configuration

1. Install MySQL Server and MySQL Workbench.
2. Create a database named `smart_data_db`.
3. Create the `sales_data` table with the required sales columns.
4. Configure your MySQL password as an environment variable.

For Windows PowerShell:

```powershell
$env:MYSQL_PASSWORD="your_mysql_password"
```

Keep your database credentials private. Never upload passwords to GitHub.

## Run the Application

Execute the following command in the project directory:

```bash
streamlit run app.py
```

The application will open in your default web browser.

## Application Workflow

1. Upload a CSV or Excel dataset.
2. Preview the uploaded dataset.
3. Run automated data cleaning.
4. Review the cleaning summary and processed data.
5. Save cleaned records to MySQL.
6. Explore sales analysis and visualizations.
7. Generate and download the Excel report.

## Excel Report Structure

The generated Excel report contains four worksheets:

1. **Sales Data:** Cleaned dataset.
2. **Summary:** Overall sales statistics.
3. **Region Analysis:** Region-wise sales performance.
4. **Product Analysis:** Product-wise sales performance.

## Future Enhancements

- Support for additional dataset formats.
- Advanced data validation and error handling.
- More interactive visualizations.
- User authentication and role-based access.
- Automated scheduled reporting.

## Author

Developed as a Python-based data processing and automation project.

## License

This project is developed for educational and learning purposes.