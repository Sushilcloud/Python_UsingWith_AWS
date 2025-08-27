# communitaing webserver with client
import json
employee_data = '''
    {
    "people": [
        {
             "name": "Sushil",
            "email": ["sushilgodiyal@gmail.com", "ravi@gmail.com"],
            "married": false
        },
        {
            "name": "Shivansh",
            "email": ["godiyal@gmail.com", "shiva@gmail.com"],
            "married": false
            }
            ]}
            '''
print(employee_data)

data=json.loads(employee_data)
print(data)
#