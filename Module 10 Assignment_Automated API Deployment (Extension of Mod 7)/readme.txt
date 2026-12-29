Name: Jeremy Perez (jperez64)
Module 10: Building an Automated CI/CD Pipeline
      Due: 04/05/2026 at 11:59 PM

Approach:

- wmata_api.py

Initialized empty list, incidents. Used requests to execute a GET request to WMATA Incidents API. Stored the   json response in the variable response_data. Created a dictionary, parameter, which sets elevators/escalators equivalent to wmata's api unitTypes ELEVATOR/ESCALATOR when added to the http path. The for-loop iterates through the list, “ElevatorIncidents”.  An if statement compares the "UnitType:" value from the api dictionary matching unit_type based on parameter elevators or escalators. For each incident matched, created a dictionary dict_incidents, containing the 4 fields, StationCode, StationName, UnitType, UnitName. Then appended it to the incidents list.  Lastly returned the list incidents using json.dumps() with argument incidents.

- test_wmata_api.py

def test_http_success(self):
Compared the get response in escalator_response variable to the expected 200 status code using self.assertEqual() with arguments (escalator_response, 200). Then compared the get elevator_response variable to the 200 status code using self.assertEqual() with arguments (elevator_response, 200).

def test_required_fields(self): 
Used a for loop to iterate through every incident, j, in json_response and a nested for loop to iterate through each field , f, in required_fields, then using self.assertIn() with arguments (f,i), verifying that "f" exists in "j".

def test_escalators(self):
Used a for loop, to iterate every object j in json_response and self.assertEqual() with agruments (j["UnitType"], "ESCALATOR"), where 'UnitType' is "ESCALATOR".

def test_elevators(self):
Used a for loop, to iterate every object j in json_response and self.assertEqual() with agruments (j["UnitType"], "ELEVATOR"), where 'UnitType' is "ELEVATOR".

Known Bugs: 
N/a

Reference: 
https://realpython.com/python-testing/#:~:text=ads-,How%20to%20Write%20Assertions%20in%20Python,-The
