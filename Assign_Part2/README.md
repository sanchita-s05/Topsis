pypi package can be accessed at https://pypi.org/project/topsis-sanchita-10155792/1.0.1/

Project Description
topsis-sanchita-102303466
Submitted by: Sanchita Sharma
Roll No: 102303466

topsis-sanchita-10155792 is a Python package for solving Multiple Criteria Decision Making (MCDM) problems using the Technique for Order Preference by Similarity to Ideal Solution (TOPSIS).
The package helps in ranking alternatives based on multiple quantitative criteria.

Installation->
Use the Python package manager pip to install the package:
pip install topsis-sanchita-102303466

Usage

Provide the input CSV file, followed by the weights vector and impacts vector, and finally the output file name.

Command format:
topsis <input_file.csv> <weights> <impacts> <output_file.csv>

Example:
topsis sample.csv "1,1,1,1" "+,+,-,+" result.csv


Weights and impacts can also be provided without quotes, but enclosing them in double quotes is recommended to avoid spacing issues.

topsis sample.csv 1,1,1,1 +,+,-,+ result.csv

Input File Format

The input file must be a CSV file with the following structure:

Model	Storage (GB)	Camera (MP)	Price ($)	Rating
M1	16	12	250	5
M2	16	8	200	3
M3	32	16	300	4
M4	32	8	275	4
M5	16	16	225	2

The first column represents the alternatives

Remaining columns represent criteria values

Example Execution
Input:
topsis sample.csv "0.25,0.25,0.25,0.25" "+,+,-,+" output.csv

Output (output.csv):

The output file will include two additional columns:

Topsis Score

Rank

Model	Topsis Score	Rank
M3	0.69	1
M4	0.53	2
M1	0.53	3
M5	0.40	4
M2	0.30	5
Notes

The package ignores the first column while performing calculations

The CSV file must contain only numeric values except the first column

Number of weights and impacts must match the number of criteria

Impacts must be specified as + (beneficial) or - (non-beneficial)

License

This project is licensed under the MIT License.