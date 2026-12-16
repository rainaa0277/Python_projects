# Weather Logger: Python + MySQL + Excel Automation Pipeline

## 1. Project objective

Build an automated weather monitoring and ETL system using Python. The application will periodically collect weather information for four predefined cities from the Open-Meteo API, validate and transform the data, store it in MySQL, generate Excel reports, and use an LLM to summarize recent weather patterns.

The project is designed as a hands-on Python automation learning project. Each component will be developed, tested, and understood independently before integration.

## 2. Real-world use case

An organization wants to monitor weather conditions across four locations without manually checking weather websites or maintaining spreadsheets.

The system should:

1. Collect temperature, humidity, wind speed, and weather conditions periodically.
2. Maintain a historical record of readings.
3. Identify missing, invalid, or unusual readings.
4. Generate Excel reports from stored MySQL data.
5. Record errors and operational events in log files.
6. Alert the operator when API requests, validation, database insertion, or report generation fail.
7. Use an LLM to produce readable summaries of recent weather data.

## 3. Data source and initial cities

**Weather API:** Open-Meteo (https://open-meteo.com/)

Initial cities:

| City | Country | Latitude | Longitude |
|---|---|---:|---:|
| Chandigarh | India | 30.7333 | 76.7794 |
| Delhi | India | 28.6139 | 77.2090 |
| Mumbai | India | 19.0760 | 72.8777 |
| Bangalore | India | 12.9716 | 77.5946 |

The coordinates will be stored in configuration rather than repeated throughout the code.

## 4. Architecture

```text
                         Open-Meteo API
                               |
                               v
                         extract.py
                       (requests / JSON)
                               |
                               v
                        transform.py
                    (pandas / validation)
                               |
                               v
                        database.py
                      (MySQL insert)
                               |
                               v
                         MySQL table
                               |
                               v
                          report.py
                    (read MySQL / Excel)
                               |
                               v
                       weather_report.xlsx
                               |
                               v
                       llm_analyzer.py
                 (summary every 10 minutes)

       main.py orchestrates the ETL steps in order.

       logger.py records execution events and errors.
       Windows Task Scheduler starts the required jobs.
```

## 5. Data fields

Each successful collection should produce a structured record similar to:

```python
{
    "city": "Chandigarh",
    "temperature": 24.5,
    "humidity": 62,
    "wind_speed": 12.3,
    "weather_code": 2,
    "observation_time": "2026-12-15T09:45",
    "fetched_at": "2026-12-15 09:47:00"
}
```

Field meanings:

- `city`: city associated with the API request.
- `temperature`: current temperature in degrees Celsius.
- `humidity`: relative humidity percentage.
- `wind_speed`: wind speed, using the unit requested from the API.
- `weather_code`: Open-Meteo weather condition code.
- `observation_time`: timestamp supplied by the API for the observation.
- `fetched_at`: local application timestamp when the data was retrieved.

`observation_time` and `fetched_at` are different: the API observation may not change every time the application fetches it.

### Planned transformed fields

- `temperature_f`: temperature converted to Fahrenheit.
- `humidity_status`: a category derived from humidity.
- `temperature_status`: a category derived from temperature.
- `record_date`: date on which the application collected the record.

Thresholds for categories will be explicitly defined and documented when the transformation phase is implemented.

## 6. Project folder structure

```text
weather_logger/
|
|-- main.py
|-- config.py
|-- extract.py
|-- transform.py
|-- database.py
|-- report.py
|-- logger.py
|-- llm_analyzer.py
|
|-- data/
|   `-- weather_report.xlsx
|
|-- logs/
|   `-- weather_logger.log
|
|-- sql/
|   `-- create_table.sql
|
|-- .env
|-- .gitignore
|-- requirements.txt
`-- README.md
```

### Module responsibilities

| File | Responsibility |
|---|---|
| `main.py` | Orchestrates the pipeline in the correct order. |
| `config.py` | Stores city coordinates and application settings. |
| `extract.py` | Calls the weather API and extracts data. |
| `transform.py` | Validates, cleans, and transforms records with pandas. |
| `database.py` | Connects to MySQL and inserts/reads records. |
| `report.py` | Reads MySQL data and creates Excel reports. |
| `logger.py` | Configures application logging. |
| `llm_analyzer.py` | Reads recent report data and requests an LLM summary. |
| `sql/create_table.sql` | Contains the SQL table definition. |
| `.env` | Stores local credentials and secrets; must not be committed. |

## 7. Development roadmap

Develop one phase at a time. Test each phase before integrating it into the full pipeline.

### Phase 1 – Python API data collection

**Objective:** Fetch current weather data for four cities and display the results.

Concepts:

- HTTP GET requests using `requests`.
- API URLs and query parameters.
- HTTP status codes and timeouts.
- JSON responses.
- Lists and nested dictionaries.
- Loops and functions.
- Return values.
- `try-except` error handling.
- Timestamps.

**Deliverable:** `extract.py` returns a list containing four structured city dictionaries.

Initial dependency:

```text
requests
```

### Phase 2 – Data cleaning and transformation

**Objective:** Convert extracted records into clean, validated tabular data.

Concepts:

- pandas DataFrames.
- Creating DataFrames from dictionaries.
- Handling missing values.
- Data type conversion.
- Adding calculated columns.
- Filtering and validating records.
- Saving and reading CSV files.

**Deliverable:** A cleaned DataFrame containing valid weather records and additional calculated fields.

### Phase 3 – MySQL integration

**Objective:** Insert transformed weather records into MySQL and read them back.

Concepts:

- MySQL connection from Python.
- Database and table creation.
- SQL `INSERT` and `SELECT`.
- Parameterized queries.
- `commit()` and `rollback()`.
- Connection and cursor management.
- Database exception handling.

**Initial table design:**

| Column | Suggested type |
|---|---|
| `id` | INT AUTO_INCREMENT PRIMARY KEY |
| `city` | VARCHAR(50) |
| `temperature` | DECIMAL(5,2) |
| `humidity` | INT |
| `wind_speed` | DECIMAL(6,2) |
| `weather_code` | INT |
| `observation_time` | DATETIME |
| `fetched_at` | DATETIME |

Each successful collection should be stored as a separate historical record, even if the API observation timestamp has not changed. We will consider duplicate prevention and retry behaviour during implementation.

**Deliverable:** MySQL contains historical weather readings for all successfully collected cities.

### Phase 4 – Logging and error monitoring

**Objective:** Record application activity and make failures visible.

Concepts:

- Python `logging` module.
- DEBUG, INFO, WARNING, ERROR, and CRITICAL levels.
- Writing logs to files.
- Exception handling across modules.
- Tracking successful and failed database insertions.
- Alert generation.

Example:

```text
09:48:00 INFO Weather extraction started
09:48:02 INFO Chandigarh data fetched
09:48:03 INFO Delhi data fetched
09:48:04 ERROR Mumbai API request failed
09:48:05 INFO 3 records inserted into MySQL
```

Initial alerts will be written to the log and displayed in the console. Email or other notifications can be added later.

### Phase 5 – Excel automation

**Objective:** Read stored MySQL records and generate an Excel report.

Concepts:

- Reading SQL query results into pandas.
- Exporting DataFrames to Excel.
- Basic `openpyxl` usage.
- Formatting headers and columns.
- Generating city-wise summaries.
- Refreshing or appending report data.

**Deliverable:** An automatically generated `data/weather_report.xlsx`.

### Phase 6 – Pipeline orchestration

**Objective:** Integrate the modules through `main.py`.

Concepts:

- Importing custom Python modules.
- Function orchestration and execution order.
- Passing data between functions.
- Return values and error propagation.
- Avoiding accidental duplicate execution.
- Managing partial failures.

**Deliverable:** One command runs the complete ETL pipeline.

### Phase 7 – Windows Task Scheduler

**Objective:** Run the pipeline automatically without manually starting Python.

Concepts:

- Creating scheduled tasks.
- Configuring the Python executable path.
- Setting the working directory.
- Passing script arguments.
- Monitoring scheduled execution.
- Preventing overlapping runs.

Planned schedules:

| Task | Frequency |
|---|---|
| Weather ETL pipeline | Every 2 minutes |
| Excel report refresh | Every 2 minutes, after successful database read |
| LLM analysis | Every 10 minutes |

The exact scheduling design will be implemented after the pipeline works manually. We will ensure that report generation and LLM analysis do not conflict with file writes.

### Phase 8 – LLM-powered weather analysis

**Objective:** Use an LLM to interpret recent weather data and produce a concise summary.

Concepts:

- Calling an LLM API from Python.
- Reading Excel data with pandas.
- Preparing structured prompts.
- Sending summarized data to an LLM.
- Parsing and saving model responses.
- Generating automated analysis reports.

Example output:

```text
WEATHER MONITORING SUMMARY

1. Delhi recorded the highest temperature in the selected period.
2. Mumbai had relatively high humidity.
3. Chandigarh temperature remained stable.
4. No major data collection failures were detected.

Analysis period: Last 10 minutes.
```

Python will perform calculations, validation, and anomaly detection. The LLM will interpret the prepared results rather than replace deterministic data-processing logic.

## 8. Expected execution volume

Assuming all scheduled executions succeed and there is no overlap:

- One ETL run every 2 minutes.
- Four city records per successful run.
- Over one hour: 30 ETL runs and up to 120 weather records.
- One LLM analysis every 10 minutes: 6 analyses per hour.

These are expected counts, not guaranteed counts. API failures, invalid records, or database errors may reduce the number of stored rows.

## 9. Python concepts practised

| Concept | Project usage |
|---|---|
| Strings | City names, timestamps, API URLs |
| Lists | Cities and collections of records |
| Dictionaries | API responses and weather records |
| Loops | Fetching data for multiple cities |
| Functions | Reusable operations |
| `requests` | API communication |
| JSON | Parsing API responses |
| `os` and `pathlib` | File and directory handling |
| `datetime` | Timestamps |
| `try-except` | Failure handling |
| `logging` | Application monitoring |
| CSV | Intermediate file handling |
| pandas | Data cleaning and transformation |
| `mysql.connector` | Database operations |
| `openpyxl` | Excel reporting |
| `subprocess` | Optional process automation |

## 10. Project completion checklist

- [ ] Fetch weather data for all four cities.
- [ ] Handle API failures and invalid records.
- [ ] Clean and transform data using pandas.
- [ ] Insert valid records into MySQL.
- [ ] Maintain historical records.
- [ ] Generate application log files.
- [ ] Record failed operations and trigger alerts.
- [ ] Generate Excel reports from MySQL.
- [ ] Schedule the ETL pipeline every 2 minutes.
- [ ] Schedule LLM analysis every 10 minutes.
- [ ] Handle failures without crashing the entire automation.
- [ ] Run the complete pipeline reliably.

## 11. Learning and development rules

1. Build one module at a time.
2. Understand each concept before integrating it.
3. Practise with small coding exercises where appropriate.
4. Do not hide errors with broad exception handling.
5. Preserve working code and avoid unnecessary rewrites.
6. Test each phase independently before moving forward.
7. Explain important code line by line, especially new Python concepts.

## 12. First development milestone

**Phase 1: Python API data collection**

Build a Python program that:

1. Defines the four cities and their coordinates.
2. Calls Open-Meteo for each city.
3. Fetches current temperature, relative humidity, wind speed, and weather code.
4. Captures the API observation time and application fetch timestamp.
5. Converts each response into a dictionary.
6. Appends each dictionary to a list.
7. Prints the four structured records.

No pandas, MySQL, Excel, logging framework, Task Scheduler, or LLM is required in this first milestone.

**Expected result:** Four cities → four dictionaries → one list → readable terminal output.

After this works, proceed to Phase 2.
