
import requests
import csv


url = "http://localhost/luedataa_kannasta_groupid_csv.php"


groupid = 9


params = {
    "groupid": groupid
}

try:
    print("Connecting to server...")

    response = requests.get(url, params=params, timeout=10)

    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list):
        raise ValueError("Unexpected API response")

    if len(data) == 0:
        print("No records found for group:", groupid)

    else:
        filename = f"measurements_group_{groupid}.csv"

        fieldnames = data[0].keys()

        with open(filename, "w", newline="", encoding="utf-8") as csvfile:

            writer = csv.DictWriter(
                csvfile,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(data)

        print("Data successfully saved!")
        print("Number of records:", len(data))
        print("CSV file:", filename)

except requests.exceptions.RequestException as e:
    print("HTTP connection error:", e)

except ValueError as e:
    print("Data processing error:", e)

except Exception as e:
    print("Error:", e)
