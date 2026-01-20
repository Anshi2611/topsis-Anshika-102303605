# Topsis-Anshika-102303605

A Python package implementing the TOPSIS (Technique for Order Preference by Similarity to Ideal Solution) method for multi-criteria decision analysis.

## Description

TOPSIS is a multi-criteria decision analysis method that identifies the best alternative based on the concept of the ideal solution. The ideal solution has the best level for all attributes, while the negative-ideal solution has the worst attribute values. TOPSIS selects the alternative that is closest to the ideal solution and farthest from the negative-ideal solution.

This package provides a command-line interface to perform TOPSIS analysis on datasets provided in CSV format.

## Installation

Install the package using pip:
```bash
pip install Topsis-Anshika-102303605
```

## Usage

The package can be used from the command line with the following syntax:
```bash
topsis <InputDataFile> <Weights> <Impacts> <ResultFileName>
```

### Parameters

- **InputDataFile**: Path to the input CSV file containing the decision matrix
- **Weights**: Comma-separated weights for each criterion (e.g., "1,1,1,2")
- **Impacts**: Comma-separated impacts for each criterion, either '+' for beneficial or '-' for non-beneficial (e.g., "+,+,-,+")
- **ResultFileName**: Path to the output CSV file where results will be saved

## Input File Format

The input CSV file must follow these rules:

1. **First column**: Contains the name or identifier of each alternative (e.g., Model name, Product ID)
2. **Remaining columns**: Contain numerical values only (criteria/attributes)
3. **Minimum requirement**: Must have at least 3 columns (1 for names + 2 or more criteria)
4. **Header row**: First row should contain column names

### Example Input File (data.csv)
```
Model,Price,Storage,Camera,Looks
M1,250,16,12,5
M2,200,16,8,3
M3,300,32,16,4
M4,275,32,8,4
M5,225,16,16,2
```

## Output File

The output CSV file will contain:

- All columns from the input file
- **Topsis Score**: A numerical score representing the relative closeness to the ideal solution
- **Rank**: Rank of each alternative (1 being the best)

Alternatives are ranked in descending order of their Topsis Score.

### Example Output File
```
Model,Price,Storage,Camera,Looks,Topsis Score,Rank
M1,250,16,12,5,0.5345,3
M2,200,16,8,3,0.3082,5
M3,300,32,16,4,0.6914,1
M4,275,32,8,4,0.5349,2
M5,225,16,16,2,0.4017,4
```

## Example

Assuming you have a file named `data.csv` with the format shown above, you can run:
```bash
topsis data.csv "1,1,1,1" "+,-,+,+" result.csv
```

This command will:
- Read data from `data.csv`
- Apply equal weights (1,1,1,1) to all four criteria
- Consider Price as beneficial (+), Storage as non-beneficial (-), Camera as beneficial (+), and Looks as beneficial (+)
- Save the results with Topsis Score and Rank to `result.csv`

## License

MIT

## Author

Anshika

---

For any issues or questions, please refer to the package documentation or contact the maintainer.