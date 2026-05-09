from weather_data import weather_data 
from transform import transform 

import sys

def main():

    extractor = weather_data()
    transformer = transform()

    raw_data=extractor.fetch_data()
    transformed_data=extractor.transform_data(raw_data)


    


if __name__ == "__main__":
   main()


