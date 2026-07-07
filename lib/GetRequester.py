import requests
import json


class GetRequester:
    """
    A reusable class for sending GET requests to a remote API endpoint
    and parsing the response into JSON.
    """

    def __init__(self, url):
        # Store the endpoint URL so it can be reused across method calls
        self.url = url

    def get_response_body(self):
        """
        Sends a GET request to self.url and returns the raw response body
        as text. This is the 'fetch' step — no parsing happens here.
        """
        response = requests.get(self.url)
        return response.content

    def load_json(self):
        """
        Converts the raw response body into a Python data structure
        (list/dict) by parsing it as JSON.
        """
        body = self.get_response_body()
        return json.loads(body)