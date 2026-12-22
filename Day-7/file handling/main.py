#input req modules
import json

#Create Data
test_cases = [{
    "id":"TC_001",
    "title":"Verify login success",
    "preconditions":"Chrome Browser",
    "steps":"open-click-insert-check",
    "expected":"Login Success"
},{
    "id":"TC_002",
    "title":"Verify checkout success",
    "preconditions":"Chrome Browser",
    "steps":"open-click-insert-check",
    "expected":"CheckOut Success"
},{
    "id":"TC_003",
    "title":"Verify signin success",
    "preconditions":"Chrome Browser",
    "steps":"open-click-insert-check",
    "expected":"Login Success"
}]

#store data in JSON file
with open("test.json","w") as f:
    json.dump(test_cases, f, indent="")
    
print("Data saved!")

#Load the data from the file
with open("test.json", "r") as f:
    loaded_data = json.load(f)
    
#display all the data.
for li in loaded_data:
    print("ID : ",li["id"])
    print("Title : ",li["title"])
print("Complete : ", loaded_data[2])
print("Ramana Raju")
print("24A85A0508")