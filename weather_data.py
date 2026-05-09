import httpx
import os
from dotenv import load_dotenv
from transform import transform as tr
from datetime import datetime
import sys

load_dotenv()

tr_obj = tr()

# Single direct request
class weather_data:
   

    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self):
        self.api_key = os.getenv("API_KEY")
        self.weather_list = ["Denver", "Indore", "Dubai"]

    def fetch_data(self):
        results = []

        for city in self.weather_list:
            params = {
            "q": city,
            "appid": self.api_key,
            }
            response = httpx.get(self.BASE_URL,params=params)


            try: 
                response = httpx.get(self.BASE_URL, params=params, timeout=10)
                response.raise_for_status()
                data = response.json()
                results.append(data)
              
                  
                    

            except httpx.HTTPStatusError as err:
                print(f"HTTP error occurred: {err.response.status_code} - {err.response.text}")

            except httpx.RequestError as err:
                print(f"Request failed: {err}")

            except Exception as err:
                print(f"error while calling API {err}")
        

        return results


    def transform_data(self, data):
        event_time=datetime.now()

        final_data=[]
        transformed_final_data=[]
        for i in data:
            for key,value in i.items():
               
                if key =='name':
                    city=value
                    final_data.append(city)

                elif key =='sys':
                    id=value.get('id')
                    final_data.append(id)
                
                elif key=='visibility':
                    visibility=value
                    final_data.append(visibility)
                    

                elif key=='weather':
                    weather_dict = value[0]
                    description=weather_dict.get('description')
                    final_data.append(description)

            
            final_data.append(event_time)
            transformed_final_data.append(final_data)
           
            final_data=[]

        tr_obj.upsert_data(transformed_final_data)

       
            

                
                       
                    

                    

                

            
                



       
    
    


