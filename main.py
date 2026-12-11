class DeliveryAddress:
    def __init__(self, city, street, building_number):
        if city is None or city.strip() == "":
            raise ValueError("City cannot be empty or whitespace.")
        if street is None or street.strip() == "":
            raise ValueError("Street cannot be empty or whitespace.")
        if building_number <= 0:
            raise ValueError("Building number must be greater than 0.")

        self.city = city.strip()
        self.street = street.strip()
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        if tracking_code is None or tracking_code.strip() == "":
            raise ValueError("Tracking code cannot be empty or whitespace.")
        if destination is None:
            raise ValueError("Destination address cannot be empty.")

        self.__tracking_code = tracking_code.strip()
        self.__description = ""
        self.__weight = 0
        self.__delivery_fee = 0

        self.set_description(description)
        self.set_weight(weight)
        self.__set_delivery_fee(delivery_fee)
        self.destination = destination

    def get_tracking_code(self):
        return self.__tracking_code

    def get_description(self):
        return self.__description

    def set_description(self, description):
        if description is None or description.strip() == "":
            raise ValueError("Description cannot be empty or whitespace.")
        self.__description = description.strip()

    def get_weight(self):
        return self.__weight

    def set_weight(self, weight):
        if weight <= 0:
            raise ValueError("Weight must be greater than 0.")
        self.__weight = weight

    def get_delivery_fee(self):
        return self.__delivery_fee

    def __set_delivery_fee(self, delivery_fee):
        if delivery_fee <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self.__delivery_fee = delivery_fee

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__set_delivery_fee(new_fee)

    def get_estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    def _print_common_info(self):
        print(f"Tracking Code: {self.__tracking_code}")
        print(f"Description  : {self.__description}")
        print(f"Weight       : {self.__weight} KG")
        print(f"Delivery Fee : {self.__delivery_fee} EGP")
        print(f"Destination  : {self.destination.get_full_address()}")

    def print_shipment(self):
        self._print_common_info()
        print(f"Estimated Cost: {self.get_estimated_cost()} EGP")


class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)

    def print_shipment(self):
        print("Standard Shipment")
        super().print_shipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.__extra_fee = 0
        self.set_extra_fee(extra_fee)

    def get_extra_fee(self):
        return self.__extra_fee

    def set_extra_fee(self, extra_fee):
        if extra_fee < 0:
            raise ValueError("Extra fee must be greater than or equal to 0.")
        self.__extra_fee = extra_fee

    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.__extra_fee

    def print_shipment(self):
        print("Express Shipment")
        self._print_common_info()
        print(f"Extra Fee    : {self.__extra_fee} EGP")
        print(f"Estimated Cost: {self.get_estimated_cost()} EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.__destination_country = ""
        self.__customs_fee = 0
        self.set_destination_country(destination_country)
        self.set_customs_fee(customs_fee)

    def get_destination_country(self):
        return self.__destination_country

    def set_destination_country(self, destination_country):
        if destination_country is None or destination_country.strip() == "":
            raise ValueError("Destination country cannot be null, empty, or whitespace.")
        self.__destination_country = destination_country.strip()

    def get_customs_fee(self):
        return self.__customs_fee

    def set_customs_fee(self, customs_fee):
        if customs_fee < 0:
            raise ValueError("Customs fee must be greater than or equal to 0.")
        self.__customs_fee = customs_fee

    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.__customs_fee

    def print_shipment(self):
        print("International Shipment")
        self._print_common_info()
        print(f"Destination Country: {self.__destination_country}")
        print(f"Customs Fee  : {self.__customs_fee} EGP")
        print(f"Estimated Cost: {self.get_estimated_cost()} EGP")


class DeliveryCenter:
    def __init__(self, center_name):
        self.__center_name = ""
        self.set_center_name(center_name)
        self.__shipments = [None] * 20

    def get_center_name(self):
        return self.__center_name

    def set_center_name(self, center_name):
        if center_name is None or center_name.strip() == "":
            raise ValueError("Center name cannot be empty or whitespace.")
        self.__center_name = center_name.strip()

    def __getitem__(self, key):
        if isinstance(key, int):
            if 0 <= key < len(self.__shipments):
                return self.__shipments[key]
            return None
        elif isinstance(key, str):
            for shipment in self.__shipments:
                if shipment is not None and shipment.get_tracking_code().lower() == key.strip().lower():
                    return shipment
            return None
        return None

    def __setitem__(self, index, value):
        if isinstance(index, int) and 0 <= index < len(self.__shipments):
            self.__shipments[index] = value

    def add_shipment(self, shipment):
        if shipment is None:
            return False
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def remove_shipment(self, tracking_code):
        if tracking_code is None or tracking_code.strip() == "":
            return False
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is not None and self.__shipments[i].get_tracking_code().lower() == tracking_code.strip().lower():
                self.__shipments[i] = None
                return True
        return False

    def print_all_shipments(self):
        print(f"\nDelivery Center {self.__center_name}")
        print("-" * 35)
        for shipment in self.__shipments:
            if shipment is not None:
                shipment.print_shipment()
                print()


def read_base_shipment_data():
    tracking_code = input("Tracking Code: ")
    description = input("Description: ")
    weight = float(input("Weight: "))
    delivery_fee = float(input("Delivery Fee: "))
    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))

    address = DeliveryAddress(city, street, building_number)
    return tracking_code, description, weight, delivery_fee, address


def main():
    center_name = input("Enter Delivery Center Name: ")
    center = DeliveryCenter(center_name)

    print("\n--- Enter Standard Shipment Data ---")
    code1, desc1, weight1, fee1, addr1 = read_base_shipment_data()
    standard = StandardShipment(code1, desc1, weight1, fee1, addr1)

    print("\n--- Enter Express Shipment Data ---")
    code2, desc2, weight2, fee2, addr2 = read_base_shipment_data()
    extra_fee = float(input("Extra Fee: "))
    express = ExpressShipment(code2, desc2, weight2, fee2, addr2, extra_fee)

    print("\n--- Enter International Shipment Data ---")
    code3, desc3, weight3, fee3, addr3 = read_base_shipment_data()
    country = input("Destination Country: ")
    customs_fee = float(input("Customs Fee: "))
    international = InternationalShipment(code3, desc3, weight3, fee3, addr3, country, customs_fee)

    print()
    if center.add_shipment(standard):
        print("Shipment Added Successfully.")
    if center.add_shipment(express):
        print("Shipment Added Successfully.")
    if center.add_shipment(international):
        print("Shipment Added Successfully.")

    center.print_all_shipments()

    search_code = input("Enter a tracking code to search: ")
    found_shipment = center[search_code]
    if found_shipment is not None:
        print("\nShipment Found:")
        found_shipment.print_shipment()
    else:
        print("Shipment not found.")

    remove_code = input("\nEnter a tracking code to remove: ")
    if center.remove_shipment(remove_code):
        print("Shipment removed successfully.")
    else:
        print("Shipment not found.")

    center.print_all_shipments()


if __name__ == "__main__":
    main()
