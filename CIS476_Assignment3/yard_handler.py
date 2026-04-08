from handler import Handler

class YardHandler(Handler):  #handles conversion from kilometers to yards.

    def handle(self, kilometers, target_unit):
        if target_unit.lower() == "yard":
            print(f"YardHandler is converting {kilometers} kilometers to yards.")
            return kilometers * 1093.61
        else:
            print(f"YardHandler cannot handle '{target_unit}' so it is passing it to the next handler.")
            return super().handle(kilometers, target_unit)