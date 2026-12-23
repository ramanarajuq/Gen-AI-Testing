req = "REQ-03,REQ-04,REQ-05"

req_list = req.split(",")

for position, req_id in enumerate(req_list, start=1):
    print(position, req_id)