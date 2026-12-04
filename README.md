# How many students does it take to share a birthday?

This project compares two probabilities. Does any pair in a class share a birthday? Does anyone share the birthday of one student chosen in advance? A match means the same month and day.

## Data and methods

The script generates all data locally. The simulated aggregate data are available under CC0 1.0. No personal birthday records are used. Each student's birthday is an independent draw from 365 equally likely days.

For a class of size n, multiply the probabilities that each arriving student avoids all preceding birthdays, starting at 365/365 and ending at (366−n)/365. Subtract this product from one to find the probability of at least one match. For a particular student, the corresponding probability is 1 − (364/365)^(n−1).

The Monte Carlo simulation uses seed 7204 and 200 batches of 100 classes, each with 23 students. Each row of batches.csv gives the batch number, the number of classes with at least one match, and the total number of classes.

## Findings

![Two birthday-match probabilities by class size](figures/probabilities.svg)

The probability of any match rises from 47.57% with 22 students to 50.73% with 23. The 23 students form 253 possible pairs. For a particular student, the probability of a match with any classmate is only 5.86%.

![Distribution of matching classes per batch of 100](figures/sampling.svg)

The simulation produced 10,206 matches at the class level out of 20,000 classes (51.03%). Counts ranged from 40 to 63 across batches of 100 classes.

## Limitations

Seasonal birth patterns, leap days and dependence between birthdays, such as those of twins, can affect the model's applicability to real classrooms.

## Reproduce the analysis

From the project root, run these commands with Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
python analysis.py
```

The script uses only the standard library. It writes batches.csv and both SVG charts in figures/, and prints the theoretical and simulated probabilities.
