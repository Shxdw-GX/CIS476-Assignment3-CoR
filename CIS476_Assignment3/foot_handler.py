from handler import Handler

class FootHandler(Handler):  #Handles conversion from kilometers to feet.

    def handle(self, kilometers, target_unit):
        if target_unit.lower() == "foot":
            print(f"FootHandler is converting {kilometers} kilometers to feet.")
            return kilometers * 3280.84
        else:
            print(f"FootHandler cannot handle '{target_unit}' so it is passing to the next handler.")
            return super().handle(kilometers, target_unit)