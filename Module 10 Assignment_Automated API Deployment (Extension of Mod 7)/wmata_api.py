import json
import requests
from flask import Flask

# API endpoint URL's and access keys
WMATA_API_KEY = "c136ce66679341b88f616ec8f03317ad"
INCIDENTS_URL = "https://api.wmata.com/Incidents.svc/json/ElevatorIncidents"
headers = {"api_key": WMATA_API_KEY, 'Accept': '*/*'}

################################################################################

app = Flask(__name__)

# get incidents by machine type (elevators/escalators)
# field is called "unit_type" in WMATA API response
@app.route("/incidents/<unit_type>", methods=["GET"])
def get_incidents(unit_type):
  # create an empty list called 'incidents'
  incidents = []
  
  # use 'requests' to do a GET request to the WMATA Incidents API
  response=requests.get(INCIDENTS_URL,headers=headers)
  # retrieve the JSON from the response
  response_data = response.json()
  
  # Sets parameters elevators/escalators equivalent to wmata's api unitTypes ELEVATOR/ESCALATOR when entered.
  parameter = { 
                "elevators": "ELEVATOR",    
                "escalators": "ESCALATOR"
                }
  # iterate through the JSON response and retrieve all incidents matching 'unit_type'
  for i in response_data["ElevatorIncidents"]:
    
    # the entered param is referenced to the get method to retrieve it's corresponding value.
    if i["UnitType"] == parameter.get(unit_type): 
      
  # for each incident, create a dictionary containing the 4 fields from the Module 7 API definition
  #   -StationCode, StationName, UnitType, UnitName
      dict_incidents = {
                        "StationCode": i["StationCode"],
                        "StationName": i["StationName"],
                        "UnitName": i["UnitName"],
                        "UnitType": i["UnitType"]
                        }
      
  # add each incident dictionary object to the 'incidents' list
      incidents.append(dict_incidents)
      
  # return the list of incident dictionaries using json.dumps()
  return json.dumps(incidents)

if __name__ == '__main__':
    app.run(debug=True)
