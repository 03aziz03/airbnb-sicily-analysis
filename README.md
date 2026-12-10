# Airbnb in Sicily: What Drives Price, Value and Performance?

Final project, Python for Data Science (Master 1).

## Questions

1. Which locations have the highest listing prices?
2. Which locations offer the best value for money?
3. What distinguishes high-performing listings from the others?
4. How do professional hosts compare with small hosts?

## Data

[Inside Airbnb](https://insideairbnb.com), Sicily, September 2026 snapshot.

The data is not included in the repository. Download these files, unzip them and place them in `data/`:

- `listings.csv`
- `calendar.csv`
- `reviews.csv`

## How to run

Install the packages listed in `requirements.txt`, then open `project.ipynb`, restart the kernel and run all cells. Reusable functions are in `src/`.

## Definitions

- **Value index:** review value score divided by price per guest (higher is better).
- **High performer:** top 25% of listings by estimated annual revenue.
- **Professional host:** host with 5 or more listings.

## Limitations

- Revenue and occupancy are Inside Airbnb estimates, not actual figures.
- The results show associations, not causes.
- The value index is strongly influenced by price.
