
import csv
def list_logs():
    with open("C:\\Stage_Project\\network_traffic.log","r",newline="",encoding="utf8") as logs:
        read_logs = csv.reader(logs)
        all_logs = [ line for line in read_logs ]

    return all_logs













