# we will fetch data from mysql every 1min interval
import os
import time
import sys
import json
from sqlalchemy import create_engine
from dotenv import load_dotenv
from groq import Groq
import pandas as pd
import logging
from datetime import datetime
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

logging.basicConfig(
    level=logging.INFO,
    filename="report_generator.log",
    format="%(asctime)s - %(levelname)s - %(message)s",
)

load_dotenv()

MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_PORT = os.getenv("PORT")
MYSQL_DB = os.getenv("DB_NAME")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

db_engine = create_engine(
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"
)

groq_client = Groq(api_key=GROQ_API_KEY)

REPORT_FILE = "weather_report.xlsx"


def generate_ai_summary(stats_df: pd.DataFrame) -> pd.DataFrame:
    columns = [
        "City",
        "Relative Rank",
        "Comfort Level",
        "Key Risk / Anomaly",
        "Recommended Action",
    ]
    summary_text = stats_df.to_string(index=False)
    prompt = f"""
You are a concise weather data analyst. Analyze the city weather data below and return ONLY a valid JSON object.
Do not use markdown, asterisks (**), or pipe characters (|).

Return a JSON object with a single key "cities" containing one object per city, sorted from warmest to coldest.
Each object must have these exact 5 keys:
- "City": Exact city name
- "Relative Rank": Short rank with temp, e.g. "Warmest (23.2 °C)", "Mild (19.5 °C)", "Cool (12.4 °C)", or "Coldest (4.1 °C)"
- "Comfort Level": 1 to 3 words, e.g. "Pleasant & Dry", "Comfortable", "Chilly", "Cold"
- "Key Risk / Anomaly": Max 5 words, e.g. "Low humidity (48%)" or "Near-freezing night drop"
- "Recommended Action": Max 8 words practical tip, e.g. "Light cotton wear; stay hydrated midday."

Weather Data:
{summary_text}
"""
    try:
        response = groq_client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1,
            reasoning_effort="low",
            max_tokens=1024,
            response_format={"type": "json_object"},
        )
        raw_json = response.choices[0].message.content
        parsed = json.loads(raw_json)
        summary_df = pd.DataFrame(parsed.get("cities", []))
        return summary_df.reindex(columns=columns)

    except Exception as err:
        logging.error("Groq API error: %s", err)
        return pd.DataFrame(
            [{"City": "Error", "Recommended Action": f"AI summary unavailable: {err}"}],
            columns=columns,
        )


def format_worksheet(ws, header_row: int = 1, bold_first_col: bool = True):
    """Apply clean headers, borders, row heights, and auto-fitted column widths."""
    header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    thin_border = Border(
        left=Side(style="thin", color="D9D9D9"),
        right=Side(style="thin", color="D9D9D9"),
        top=Side(style="thin", color="D9D9D9"),
        bottom=Side(style="thin", color="D9D9D9"),
    )

    for cell in ws[header_row]:
        if cell.value is not None:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="left", vertical="center")
            cell.border = thin_border
    ws.row_dimensions[header_row].height = 24

    for row in ws.iter_rows(min_row=header_row + 1, max_row=ws.max_row):
        ws.row_dimensions[row[0].row].height = 22
        for idx, cell in enumerate(row):
            if cell.value is not None:
                cell.border = thin_border
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
                if bold_first_col and idx == 0:
                    cell.font = Font(bold=True)

    for col in ws.columns:
        col_letter = col[0].column_letter
        lengths = [len(str(c.value or "")) for c in col if c.row >= header_row]
        ws.column_dimensions[col_letter].width = (max(lengths) if lengths else 12) + 5


def build_excel_report():
    # 1. Read data from MySQL
    raw_df = pd.read_sql("SELECT * FROM weather_data_2026", con=db_engine)
    if raw_df.empty:
        print("No data in weather_data_2026 yet. Waiting for next cycle...")
        return

    # 2. Build city-level summary statistics
    stats_df = (
        raw_df.groupby("city")
        .agg(
            readings=("observation_time", "count"),
            latest_temp_C=("temperature_C", "last"),
            min_temp_C=("temperature_C", "min"),
            max_temp_C=("temperature_C", "max"),
            avg_temp_C=("temperature_C", "mean"),
            avg_humidity_pct=("humidity_%", "mean"),
            latest_status=("temperature_status", "last"),
        )
        .round(2)
        .reset_index()
    )

    # 3. Get AI insights from Groq as a structured DataFrame
    summary_df = generate_ai_summary(stats_df)
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 4. Write to a temporary file first, then atomically replace the target Excel file
    temp_file = "temp_weather_report.xlsx"
    with pd.ExcelWriter(temp_file, engine="openpyxl") as writer:
        # Write AI_Summary with a timestamp banner on Row 1 and the table starting at Row 3
        summary_df.to_excel(writer, sheet_name="AI_Summary", index=False, startrow=2)
        ws_ai = writer.sheets["AI_Summary"]
        ws_ai["A1"] = f"Generated At: {generated_at}"
        ws_ai["A1"].font = Font(bold=True, size=11, color="1F4E78")
        format_worksheet(ws_ai, header_row=3, bold_first_col=True)

        # Write City_Stats and Raw_Data with clean formatting
        stats_df.to_excel(writer, sheet_name="City_Stats", index=False)
        format_worksheet(writer.sheets["City_Stats"], header_row=1, bold_first_col=True)

        raw_df.to_excel(writer, sheet_name="Raw_Data", index=False)
        format_worksheet(writer.sheets["Raw_Data"], header_row=1, bold_first_col=False)

    os.replace(temp_file, REPORT_FILE)
    print(f"[{pd.Timestamp.now().strftime('%H:%M:%S')}] Updated {REPORT_FILE} ({len(raw_df)} rows)")
    logging.info("Successfully generated %s with %d rows", REPORT_FILE, len(raw_df))


if __name__ == "__main__":
    print("Starting 1-minute Excel + Groq report generator. Press Ctrl+C to stop.")
    while True:
        try:
            build_excel_report()
            time.sleep(950)
        except PermissionError:
            # Happens on Windows if you currently have weather_report.xlsx open in Excel
            print("Warning: Close weather_report.xlsx so Python can update it. Retrying in 60s...")
            logging.warning("PermissionError: weather_report.xlsx is open in another program.")
            time.sleep(950)
        except KeyboardInterrupt:
            print("Stopping report generator.")
            sys.exit()
        except Exception as e:
            print(f"Error generating report: {e}")
            logging.error("Unexpected error: %s", e)
            time.sleep(950)
