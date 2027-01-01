# Roadmap

One item a day. An item is done when its criterion is met and the tests pass.

**Question:** how many people travel from Toledo (45168) to Madrid (28079) to work or study, and at what time? How does it compare with other municipalities?

**Data:** the full week from Monday 14 to Sunday 20 October 2024. It is before the method change of 1 July 2025.

## Week of 4 to 8 January 2027

- [x] **Starting point.** Download a day safely and read it with Spark, with CI and a check on real data.
- [ ] Monday 4. **Profile one real day.** A command that prints rows, `NA` values per column, duplicated rows, distinct codes, ranges of `viajes` and `viajes_km`, and the values of each category. Findings go in `docs/data-profile.md`. Criterion: tests on invented rows, and every figure in the document comes from the command's output in "Real data check".
- [ ] Tuesday 5. **Clean with PySpark.** Fixed types (`viajes` as DECIMAL), `NA` as null, English column names, and Parquet partitioned by date. A `.gz` file cannot be split, so Spark reads each one with a single task; Parquet fixes that. Criterion: tests for each rule, and running it twice gives the same result.
- [ ] Wednesday 6. **Final tables and quality checks.** Trips by origin, destination, hour and activity. Criterion: the totals match the clean data, and bad data stops the run before replacing the previous tables.
- [ ] Thursday 7. **Findings and page.** Answer the question with the full week, and build a static page. Criterion: each figure can be reproduced with a command.
- [ ] Friday 8. **Close.** README with results, diagram, decisions and limits. Criterion: its commands work, its links open, and it only describes what is in `main`.
