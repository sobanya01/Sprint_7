import requests
from routes import Order

class OrderService:
    def create_order(self, payload):
        return requests.post(Order.ORDER_URL, data=payload)
    
    def cancel_order(self, track_no):
        return requests.put(Order.CANCEL_ORDEER_URL+str(track_no))
    
    def orders_list(self):
        return requests.get(Order.ORDER_URL)

        