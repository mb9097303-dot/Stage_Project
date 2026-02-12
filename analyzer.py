from reader import *
def tag_logs():
    data = list_logs()
    tagged_list = [log + ["LARGE"] if int(log[5]) > 5000 else log + ["NORMAL"] for log in data]
    return tagged_list