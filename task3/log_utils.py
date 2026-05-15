from rich.console import Console
from rich.table import Table


def parse_log_line(line: str) -> dict:
    parts = line.strip().split(' ')

    if len(parts) < 4:
        return {
            "date": "",
            "time": "",
            "level": "",
            "message": line.strip()
            }
    
    date, time, level, *message = parts

    return {
        "date": date,
        "time": time,
        "level": level,
        "message": ' '.join(message)
        }
    
def load_logs(file_path: str) -> list:
    logs_list = []

    try:
        with open(file_path, encoding='UTF-8') as file:
            for line in file:
                logs_list.append(parse_log_line(line))
            return logs_list
    except Exception as error:
        print(f"Error opening file '{file_path}': {error}")
        return []

def filter_logs_by_level(logs: list, level: str) -> list:
    filtered_logs = [log for log in logs if log["level"] == level.upper()]
    return filtered_logs

def count_logs_by_level(logs: list) -> dict:
    log_counts = {}
    
    for log in logs:
        log_counts[log["level"]] = log_counts.get(log["level"], 0) + 1
        
    return log_counts

def display_log_counts(counts: dict):
    table = Table()
    console = Console()

    colors = {
        "INFO": "green",
        "ERROR": "red",
        "DEBUG": "cyan",
        "WARNING": "dim yellow"
    }

    table.add_column("Рівень логування")
    table.add_column("Кількість")

    for key, value in counts.items():
        color = colors.get(key, "white")
        table.add_row(key, str(value), style=color)

    console.print(table)