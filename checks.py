
from reader import *
def list_of_all_external_IPs():
    data = list_logs()
    external_list = [line[1] for line in data if not line[1].startswith(("192.168", "10."))]
    return external_list




