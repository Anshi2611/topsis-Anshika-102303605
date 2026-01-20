# TOPSIS Assignment – Complete Project

**Author:** Anshika Gupta  
**Roll Number:** 102303605  
**Degree:** B.Tech Computer Science Engineering  
**Assignment:** Multi-Criteria Decision Making using TOPSIS

---

## Project Overview

This project is a comprehensive implementation of the TOPSIS (Technique for Order Preference by Similarity to Ideal Solution) method for multi-criteria decision analysis. The assignment includes three distinct implementations:

1. **Command-Line Interface (CLI) Program** – A Python script that accepts parameters via command line
2. **Python Package** – A distributable PyPI-style package installable via pip
3. **Streamlit Web Application** – An interactive web interface for TOPSIS analysis

All three implementations follow the same core TOPSIS algorithm but provide different interfaces for user interaction.

---

## What is TOPSIS?

**TOPSIS** (Technique for Order Preference by Similarity to Ideal Solution) is a multi-criteria decision analysis method developed by Hwang and Yoon in 1981. 

### Key Concept

TOPSIS is based on the principle that the best alternative should have:
- The **shortest geometric distance** from the **Positive Ideal Solution** (PIS)
- The **farthest geometric distance** from the **Negative Ideal Solution** (NIS)

### Algorithm Steps

1. **Normalize** the decision matrix
2. **Apply weights** to the normalized matrix
3. **Determine** the ideal best and ideal worst solutions
4. **Calculate** the Euclidean distance from ideal best and ideal worst
5. **Calculate** the TOPSIS score (relative closeness to the ideal solution)
6. **Rank** the alternatives based on TOPSIS scores

---

## Project Structure
```
TOPSIS-Assignment/
│
├── Part1-CLI/
│   ├── topsis.py                 # Main CLI program
│   ├── data.csv                  # Sample input file
│   └── result.csv                # Sample output file
│
├── Part2-Package/
│   ├── setup.py                  # Package setup file
│   ├── Topsis_Anshika_102303605/
│   │   ├── __init__.py
│   │   └── topsis.py             # Core TOPSIS implementation
│   ├── README.md                 # Package documentation
│   └── LICENSE
│
├── Part3-Streamlit/
│   ├── app.py                    # Streamlit application
│   ├── requirements.txt          # Dependencies
│   └── sample_data.csv           # Sample dataset
│
└── README.md                     # This file
```

---

## Part 1: Command-Line Interface (CLI)

### Description

A Python script that performs TOPSIS analysis through the command line. It accepts input parameters as command-line arguments and generates a result CSV file.

### Features

- Input validation (minimum 3 columns, numerical data)
- Error handling for incorrect weights and impacts
- Automatic normalization and ranking
- CSV output with TOPSIS scores and ranks

### Usage
```bash
python topsis.py <InputDataFile> <Weights> <Impacts> <ResultFileName>
```

### Parameters

- **InputDataFile**: Path to input CSV file
- **Weights**: Comma-separated numerical weights (e.g., "1,1,1,2")
- **Impacts**: Comma-separated impacts, '+' for beneficial, '-' for non-beneficial (e.g., "+,+,-,+")
- **ResultFileName**: Name of the output CSV file

### Example Command
```bash
python topsis.py data.csv "1,1,1,1" "+,+,-,+" result.csv
```

### Input File Format

The input CSV must have:
- First column: Alternative names/identifiers
- Remaining columns: Numerical criteria values (minimum 2 criteria)
- Header row with column names

**Example (data.csv):**
```csv
Model,Price,Storage,Camera,Looks
M1,250,16,12,5
M2,200,16,8,3
M3,300,32,16,4
M4,275,32,8,4
M5,225,16,16,2
```

### Output File Format

The output CSV contains all input columns plus:
- **Topsis Score**: Numerical score (0 to 1)
- **Rank**: Position ranking (1 = best)

---

## Part 2: Python Package

### Description

A PyPI-style distributable package that can be installed using pip and executed from the command line.

### Package Name
```
Topsis-Anshika-102303605
```

### Installation
```bash
pip install Topsis-Anshika-102303605
```

### Usage After Installation

Once installed, the package can be used directly from the command line:
```bash
topsis <InputDataFile> <Weights> <Impacts> <ResultFileName>
```

### Example
```bash
topsis data.csv "1,1,1,1" "+,+,-,+" result.csv
```

### Building the Package Locally

To build and install the package from source:
```bash
cd Part2-Package
python setup.py sdist bdist_wheel
pip install dist/Topsis-Anshika-102303605-1.0.0.tar.gz
```

---

## Part 3: Streamlit Web Application

### Description

An interactive web-based application built using Streamlit that provides a user-friendly interface for TOPSIS analysis.

### Features

- **CSV File Upload**: Upload decision matrix directly through the browser
- **Interactive Input**: Enter weights and impacts through text boxes
- **Email Validation**: Accepts user email (for academic demonstration)
- **Data Preview**: Display uploaded data in tabular format
- **Real-time Results**: View TOPSIS scores and rankings
- **Download Results**: Export results as CSV file
- **Email Simulation**: Demonstrates email delivery workflow (simulated for academic purposes)

### Live Demo

🔗 **Access the application here:**  
[https://topsis-anshika-102303605-n8xdqqdhezcasekzczdfjt.streamlit.app/](https://topsis-anshika-102303605-n8xdqqdhezcasekzczdfjt.streamlit.app/)

### Running Locally
```bash
cd Part3-Streamlit
pip install -r requirements.txt
streamlit run app.py
```

### How to Use

1. **Upload CSV File**: Click "Browse files" and select your input CSV
2. **Enter Weights**: Provide comma-separated weights (e.g., "1,1,1,2")
3. **Enter Impacts**: Provide comma-separated impacts (e.g., "+,+,-,+")
4. **Enter Email**: Provide your email address (for demonstration purposes)
5. **Submit**: Click the submit button to process
6. **View Results**: See input data and ranked results in tables
7. **Download**: Download the result CSV file

---

## Email Handling Explanation

### Academic Simulation

For this academic assignment, the email delivery feature is **simulated**. When a user enters their email address and submits the form:

- The email is **validated** for correct format
- A success message is displayed indicating "Email sent"
- **No actual email is delivered** in the current implementation

### Real-World Implementation

In a production environment, email delivery would be implemented using:
- **SMTP Protocol** (e.g., via `smtplib` in Python)
- **Email Services** such as SendGrid, Mailgun, or AWS SES
- **Secure Credentials** stored as environment variables

### Why Simulation?

- **Educational Purpose**: This project demonstrates the workflow without requiring SMTP credentials
- **Security**: Avoids exposing sensitive email credentials in academic submissions
- **Simplicity**: Focuses on the TOPSIS algorithm implementation

---

## Technologies Used

### Programming Language
- **Python 3.8+**

### Libraries and Frameworks
- **NumPy** – Numerical computations and matrix operations
- **Pandas** – Data manipulation and CSV handling
- **Streamlit** – Web application framework
- **sys, os** – Command-line argument handling

### Development Tools
- **setuptools** – Package distribution
- **pip** – Package installation
- **Git** – Version control

---

## Input Validation and Error Handling

All three implementations include robust validation:

### File Validation
- Checks if the file exists
- Verifies CSV format
- Ensures minimum 3 columns (1 name + 2 criteria)

### Data Validation
- Confirms all criteria columns contain numerical values only
- Validates no missing or null values in numerical columns

### Parameter Validation
- Number of weights matches number of criteria
- Number of impacts matches number of criteria
- Weights are numerical and positive
- Impacts are either '+' or '-'

### Error Messages
Clear and descriptive error messages guide users to correct their inputs.

---

## Author Details

**Name:** Anshika Gupta  
**Roll Number:** 102303605  
**Course:** B.Tech Computer Science Engineering  
**Institution:** Thapar Institute of Engineering and Technology  

---

## Academic Disclaimer

This project is developed as part of an academic assignment for the course **UCS654 - Predictive Analytics using Statistics**. 

### Purpose
- Demonstrate understanding of multi-criteria decision-making methods
- Showcase Python programming and package development skills
- Implement real-world data analysis techniques

### Usage
This project is intended for **educational and academic evaluation purposes only**. 

---

## License

MIT License - Free to use for educational purposes.

---

## Acknowledgments

- TOPSIS method developed by Hwang and Yoon (1981)
- Course instructor and teaching assistants for guidance
- Streamlit community for excellent documentation

---

**Submission Date:** January 2026  
**Course Code:** UCS654