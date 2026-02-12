
from reader import *
def list_of_all_sensitive_ports():
    data = list_logs()
    sensitive_ports = ("22", "23", "3389")
    result = [line for line in data if line[3] in sensitive_ports]
    return result

