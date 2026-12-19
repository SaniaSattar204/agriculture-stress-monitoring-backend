import csv
from datetime import date
from io import StringIO

# The synthetic dataset in the project brief uses several display names.
ALIASES = {
    "date": "observation_date", "observation_date": "observation_date",
    "sm%": "soil_moisture", "soil_moisture": "soil_moisture",
    "airt": "temperature_c", "air_temp": "temperature_c", "temperature_c": "temperature_c",
    "rh%": "humidity_pct", "rh": "humidity_pct", "humidity_pct": "humidity_pct",
    "rainfall_mm": "rainfall_mm",
    "ndvi": "ndvi", "ndmi": "ndmi",
    "stress": "stress_label", "stress_label": "stress_label",
    "source_dataset": "source_dataset", "source": "source_dataset",
}
NUMERIC_FIELDS = {"soil_moisture", "temperature_c", "rainfall_mm", "humidity_pct", "ndvi", "ndmi"}
REQUIRED = {"observation_date"}


def validate_csv_bytes(content: bytes) -> dict:
    try:
        text = content.decode("utf-8-sig")
        reader = csv.DictReader(StringIO(text))
        if not reader.fieldnames:
            return {"total_rows": 0, "valid_rows": 0, "invalid_rows": 0,
                    "errors": ["CSV has no header row"], "valid_records": []}
        normalized_headers = {h.strip().lower(): h for h in reader.fieldnames if h}
        mapped = {ALIASES[k]: original for k, original in normalized_headers.items() if k in ALIASES}
        missing = sorted(REQUIRED - set(mapped))
        if missing:
            return {"total_rows": 0, "valid_rows": 0, "invalid_rows": 0,
                    "errors": [f"Missing required column: {x}" for x in missing],
                    "valid_records": []}

        valid_records, errors = [], []
        total = 0
        for line_no, row in enumerate(reader, start=2):
            total += 1
            record, row_errors = {}, []
            raw_date = (row.get(mapped["observation_date"]) or "").strip()
            try:
                # Accept only the unambiguous ISO format required by the backend guide.
                record["observation_date"] = date.fromisoformat(raw_date)
            except ValueError:
                row_errors.append(f"Row {line_no}: date must use YYYY-MM-DD")
            for field in NUMERIC_FIELDS:
                if field not in mapped:
                    record[field] = None
                    continue
                raw = (row.get(mapped[field]) or "").strip()
                if raw == "":
                    record[field] = None
                    continue
                try:
                    value = float(raw)
                    if field == "humidity_pct" and not 0 <= value <= 100:
                        raise ValueError()
                    if field in {"ndvi", "ndmi"} and not -1 <= value <= 1:
                        raise ValueError()
                    if field in {"soil_moisture", "rainfall_mm"} and value < 0:
                        raise ValueError()
                    record[field] = value
                except ValueError:
                    row_errors.append(f"Row {line_no}: invalid value for {field}")
            for field in ("stress_label", "source_dataset"):
                record[field] = (row.get(mapped[field]) or "").strip() or None if field in mapped else None
            if row_errors:
                errors.extend(row_errors)
            else:
                valid_records.append(record)

        return {"total_rows": total, "valid_rows": len(valid_records),
                "invalid_rows": total - len(valid_records), "errors": errors,
                "valid_records": valid_records}
    except UnicodeDecodeError:
        return {"total_rows": 0, "valid_rows": 0, "invalid_rows": 0,
                "errors": ["CSV must be UTF-8 encoded"], "valid_records": []}
