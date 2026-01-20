# Topsis-Shaurya-102317151

A robust **Python Command-Line Tool for TOPSIS Analysis** (Technique for Order Preference by Similarity to Ideal Solution).  
This package enables multi-criteria decision analysis by evaluating and ranking alternatives using **user-defined weights and impact directions**.

---

### Installation:
```bash
pip install topsis-102317151
```

---

## ✨ Key Capabilities

- Supports both **CSV** and **Excel (.xlsx)** file formats
- Fully command-line driven interface
- Comprehensive input validation and error handling
- Robust file format verification
- Complete TOPSIS algorithm implementation
- Generates ranked output with **Performance Score** and **Final Rank**

---

## Understanding TOPSIS

TOPSIS is a proven **Multi-Criteria Decision Analysis (MCDM)** technique used for rational decision-making.

> **Core Principle:**  
The optimal alternative should be:
- **Nearest** to the positive ideal solution
- **Farthest** from the negative ideal solution

---

## 📋 Input Data Requirements

Accepted file formats:
- **CSV** (`.csv`)
- **Excel** (`.xlsx`)

### Expected Structure:

| Model    | Param1 | Param2 | Param3 | Param4 | Param5 |
| -------- | ------ | ------ | ------ | ------ | ------ |
| Option1  | 0.67   | 0.45   | 6.5    | 42.6   | 12.56  |
| Option2  | 0.60   | 0.36   | 3.6    | 53.3   | 14.47  |
| Option3  | 0.82   | 0.67   | 3.8    | 63.1   | 17.1   |

📌 **Important Notes:**
- Column 1: Identifier/Label (text)
- Remaining columns: Numerical values only

---

## ⚡ Usage Instructions

### 🔸 Command Structure:
```bash
python topsis.py <InputDataFile> <WeightVector> <ImpactVector> <ResultFile>
```

### 🔸 Example:
```bash
python topsis.py data.csv "1,1,1,2,1" "+,+,-,+,+" output.csv
```

### Output Format:

| Model   | Param1 | Param2 | Param3 | Param4 | Param5 | Performance Score | Final Rank |
| ------- | ------ | ------ | ------ | ------ | ------ | ----------------- | ---------- |
| Option1 | 0.67   | 0.45   | 6.5    | 42.6   | 12.56  | 0.645             | 2          |
| Option2 | 0.60   | 0.36   | 3.6    | 53.3   | 14.47  | 0.782             | 1          |
| Option3 | 0.82   | 0.67   | 3.8    | 63.1   | 17.1   | 0.432             | 3          |

---

## 🔧 Parameters Explained

- **InputDataFile**: Path to your dataset (CSV/XLSX)
- **WeightVector**: Comma-separated weights (e.g., "1,2,1,3,2")
- **ImpactVector**: Criteria directions using + (maximize) or - (minimize)
- **ResultFile**: Destination path for ranked results

---

## 📬 Developer Information

### Shaurya Verma
Computer Science & Engineering Student  
**Roll Number:** 102317151

---

## 📄 License

This project is available under the MIT License.
