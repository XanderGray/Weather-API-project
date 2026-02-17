#basic imports
from flask import Flask, render_template, request
import requests

app = Flask(__name__) #runs the flask app

Link = "https://api.openweathermap.org/data/2.5/forecast?q=" #Link to API
ApiKey = "5fd30a558c326188ca57697a5a976213" #MyApiKey

#sets the deafult template to the WeatherFrontend
@app.route("/")
def index():
    return render_template("WeatherFrontend.html")

#sets the command for retricing the data when it is ran in html
@app.route("/RecieveData", methods=["POST"])
def RecieveData():
    Area = request.form.get("location") #gets the location the user entered into the frontend

    api = Link + str(Area) + "&mode=json&units=metric&APIKEY=" + ApiKey #combination to get the API link

    response = requests.get(api) #retrieves the api link

    if str(response) == "<Response [404]>": #if there is an error located the area entered the script below tells the user the area doesnt exist
        return"<script>alert('This area does not exist'); window.location.href='/';</script>"
    else:
        data = response.json() #Displays the api in a json format
        weather_data = [] #sets up a list to store data from the API

        for i in range(0, len(data["list"]), 8): #creates a for loop in order to retrieve the select data from the API
            forecast = data["list"][i] 
            weather_data.append({ 
                "date": forecast["dt_txt"].split(" ")[0], #the date is added to the list
                "temp": forecast["main"]["temp"], #the temperature is added to the list
                "description": forecast["weather"][0]["description"].title(), # the forecast description (e.g raining) is added to the list
                "icon": forecast["weather"][0]["icon"] #the weather icon (eg. clouds for cloudy) is added to the list
                })           
        return render_template("WeatherFrontend.html", weather_data=weather_data, Area=Area)  #sends the weather data and the location entered back to the html file
    
    

if __name__ == "__main__":
    app.run(debug=True) #keeps the debugger on the flask app
