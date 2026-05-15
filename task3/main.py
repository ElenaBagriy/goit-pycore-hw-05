import sys
from log_utils import load_logs, filter_logs_by_level, count_logs_by_level, display_log_counts


def main(args):
    if len(args) < 2:
        print("Please insert the right command 'python main.py <logfile> [level]'")
        return

    logs_list = load_logs(args[1])

    if not logs_list:
        return
    
    log_counts = count_logs_by_level(logs_list)

    if len(args) >= 3:
        filtered_logs_list = filter_logs_by_level(logs_list, args[2])

        if not filtered_logs_list:
            print(f"No logs found for level '{args[2].upper()}'")
            return
        
        display_log_counts(log_counts)
        print(f"Деталі логів для рівня '{args[2].upper()}':")
        
        for log in filtered_logs_list:
            print(f"{log['date']} {log['time']} - {log['message']}")
        return
    
    display_log_counts(log_counts)

if __name__ == "__main__":
    main(sys.argv)
    