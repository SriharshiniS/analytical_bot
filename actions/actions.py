from rasa_sdk import Action
from rasa_sdk.executor import CollectingDispatcher
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

class ActionGetMetrics(Action):

    def name(self):
        return "action_get_metrics"

    def run(self, dispatcher, tracker, domain):
        conn = sqlite3.connect("analytics.db")
        df = pd.read_sql_query("SELECT * FROM sales", conn)

        total = df["revenue"].sum()
        avg = df["revenue"].mean()

        dispatcher.utter_message(
            text=f"Total Revenue: {total}\nAverage Revenue: {avg}"
        )

        return []


class ActionShowChart(Action):

    def name(self):
        return "action_show_chart"

    def run(self, dispatcher, tracker, domain):
        conn = sqlite3.connect("analytics.db")
        df = pd.read_sql_query("SELECT * FROM sales", conn)

        plt.bar(df["product"], df["revenue"])
        plt.title("Sales Chart")
        plt.xlabel("Product")
        plt.ylabel("Revenue")
        plt.savefig("chart.png")
        plt.close()

        dispatcher.utter_message(text="Chart saved as chart.png")

        return []