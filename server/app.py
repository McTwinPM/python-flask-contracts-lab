#!/usr/bin/env python3
import os
from flask import Flask, request, current_app, g, make_response

contracts = [{"id": 1, "contract_information": "This contract is for John and building a shed"},{"id": 2, "contract_information": "This contract is for a deck for a buisiness"},{"id": 3, "contract_information": "This contract is to confirm ownership of this car"}]
customers = ["bob","bill","john","sarah"]
app = Flask(__name__)

@app.before_request
def app_path():
    g.app_path = os.path.dirname(os.path.abspath(__file__))

@app.route('/contract/<id>')
def get_contract(id):
    for contract in contracts:
        if contract["id"] == int(id):
            return contract["contract_information"], 200
    status_code = 404
    response_body = f'Contract not found'

    return make_response(response_body, status_code)

@app.route('/customer/<customer_name>')
def get_customer(customer_name):
    for customer in customers:
        if customer == customer_name:
            return {"name": customer_name}, 204
    status_code = 404
    response_body = f'Customer not found'

    return make_response(response_body, status_code)

if __name__ == '__main__':
    app.run(port=5555, debug=True)
