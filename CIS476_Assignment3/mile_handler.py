from handler import Handler

class MileHandler(Handler):  #Handles conversion from kilometers to miles.

    def handle(self, kilometers, target_unit):
        if target_unit.lower() == "mile":
            print(f"MileHandler is converting {kilometers} kilometers to miles.")
            return kilometers * 0.621371
        else:
            print(f"MileHandler cannot handle '{target_unit}' so it is passing to the next handler.")
            return super().handle(kilometers, target_unit)