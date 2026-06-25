import requests
import mysql.connector
import json
from datetime import datetime


# mysql connection
def get_connection():
    return mysql.connector.connect(
        host="localhost", user="root", password="Nikhitha@550", database="weather_db"
    )


def check_weather():
    conn = get_connection()
    cursor = conn.cursor()

    Api_key = "28370cd334184637b1390937261406"
    city = input("enter city:")

    url = f"http://api.weatherapi.com/v1/current.json?key={Api_key}&q={city}"

    try:
        response = requests.get(url)
        data = response.json()
        # check api error
        if "error" in data:
            print("API Error:", data["error"]["message"])
            return
        city_name = data["location"]["name"]
        country = data["location"]["country"]
        temp = data["current"]["temp_c"]
        humidity = data["current"]["humidity"]
        wind = data["current"]["wind_kph"]
        condition = data["current"]["condition"]["text"]
        now = datetime.now()
        search_date = now.date()
        search_time = now.time()
        print("\n---------------")
        print("city  :", city_name)
        print("country  :", country)
        print("temperature :", temp, "°c")
        print("Humidity    :", humidity, "%")
        print("Wind Speed  :", wind, "km/h")
        print("Condition   :", condition)
        query = """
        insert into weather_reports(      
        city,
        country,
        temperature,
        humidity,
        wind_speed,
        condition_text,
        search_date,
        search_time,
        raw_response
        )
        values(%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """
        values = (
            city_name,
            country,
            temp,
            humidity,
            wind,
            condition,
            search_date,
            search_time,
            json.dumps(data),
        )

        cursor.execute(query, values)
        conn.commit()
        print("\n weather data saved successfully!")
    except Exception as e:
        print("failed to save data")
        print("Error:", e)
    finally:
        conn.close()


def view_history():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
        SELECT
            id,
            city,
            temperature,
            condition_text,
            search_date,
            search_time
        FROM weather_reports
        ORDER BY id DESC
        """)

        rows = cursor.fetchall()

        print("\nWeather History")
        print("--------------------")

        if len(rows) == 0:
            print("No records found.")
        else:
            for row in rows:
                print(row)

    except Exception as e:
        print("Failed to fetch history")
        print("Error:", e)

    finally:
        conn.close()


def main():
    while True:
        print("\n========weather menu=======")
        print("1.check weather")
        print("2.view weather History")
        print("3.Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            check_weather()
        elif choice == "2":
            view_history()
        elif choice == "3":
            print("Thank you")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
