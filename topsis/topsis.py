import sys
import pandas as pd
import numpy as np

def error(msg):
    print(f"Error: {msg}")
    sys.exit(1)

def main():
    # 1. Check number of arguments
    if len(sys.argv) != 5:
        error("Incorrect number of parameters")

    input_file = sys.argv[1]
    weights = sys.argv[2]
    impacts = sys.argv[3]
    output_file = sys.argv[4]

    # 2. Read input file
    try:
        data = pd.read_csv(input_file)
    except FileNotFoundError:
        error("Input file not found")

    # 3. Minimum columns check
    if data.shape[1] < 3:
        error("Input file must contain three or more columns")

    # 4. Numeric values check
    try:
        matrix = data.iloc[:, 1:].astype(float)
    except ValueError:
        error("From 2nd to last columns must contain numeric values only")

    # 5. Weights & impacts processing
    weights = weights.split(',')
    impacts = impacts.split(',')

    if len(weights) != matrix.shape[1] or len(impacts) != matrix.shape[1]:
        error("Number of weights, impacts and columns must be same")

    try:
        weights = list(map(float, weights))
    except:
        error("Weights must be numeric")

    for i in impacts:
        if i not in ['+', '-']:
            error("Impacts must be either + or -")

    # 6. Normalization
    norm = matrix / np.sqrt((matrix ** 2).sum())

    # 7. Apply weights
    weighted = norm * weights

    # 8. Ideal best and worst
    ideal_best = []
    ideal_worst = []

    for i in range(len(impacts)):
        if impacts[i] == '+':
            ideal_best.append(weighted.iloc[:, i].max())
            ideal_worst.append(weighted.iloc[:, i].min())
        else:
            ideal_best.append(weighted.iloc[:, i].min())
            ideal_worst.append(weighted.iloc[:, i].max())

    ideal_best = np.array(ideal_best)
    ideal_worst = np.array(ideal_worst)

    # 9. Distance calculation
    d_pos = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    d_neg = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    # 10. TOPSIS score
    score = d_neg / (d_pos + d_neg)

    data["Topsis Score"] = score
    data["Rank"] = data["Topsis Score"].rank(ascending=False).astype(int)

    # 11. Save output
    data.to_csv(output_file, index=False)
    print("TOPSIS analysis completed successfully")

if __name__ == "__main__":
    main()
