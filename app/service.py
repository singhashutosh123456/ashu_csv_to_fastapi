import pandas as pd
from functools import lru_cache


FILE_PATH = "data/students.csv"

@lru_cache()
def load_data():
    try:
        df = pd.read_csv(FILE_PATH)

        # Clean data
        df.columns = df.columns.str.strip()

        # Normalize text fields
        df["major"] = df["major"].str.lower()
        df["status"] = df["status"].str.lower()

        # Handle missing GPA
        df["gpa"] = pd.to_numeric(df["gpa"], errors="coerce")

        # Fill missing values safely
        df = df.fillna({
            "gpa": None,
            "major": "unknown"
        })

        return df.to_dict(orient="records")

    except Exception as e:
        raise Exception(f"CSV Load Error: {str(e)}")


def get_all_data():
    return load_data()


def get_by_id(student_id: str):
    data = load_data()
    for item in data:
        if item["student_id"] == student_id:
            return item
    return None


def filter_data(major=None, city=None, status=None, min_gpa=None):
    data = load_data()

    if major:
        data = [d for d in data if d["major"] == major.lower()]

    if city:
        data = [d for d in data if city.lower() in d["city"].lower()]

    if status:
        data = [d for d in data if d["status"] == status.lower()]

    if min_gpa is not None:
        data = [d for d in data if d["gpa"] and d["gpa"] >= min_gpa]

    return data


def paginate(data, page=1, size=10):
    start = (page - 1) * size
    end = start + size
    return data[start:end]